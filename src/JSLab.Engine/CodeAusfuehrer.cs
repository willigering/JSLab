using System.Diagnostics;
using System.Globalization;
using System.Text;
using System.Text.Json;

namespace JSLab.Engine;

/// <summary>
/// Führt JavaScript des Nutzers mit dem mitgelieferten Node.js aus – in einem eigenen Prozess
/// (node ausfuehren.js). Ausgaben kommen live in die Konsole der App, input() fragt wie
/// Console.ReadLine bei SharpLab nach. Stoppen, Aufgabenwechsel und Zeitlimit beenden den Prozess.
/// Syntaxfehler werden mit Zeile gemeldet, Laufzeitfehler mit Zeile im Code des Nutzers.
/// </summary>
public static class CodeAusfuehrer
{
    public const string Dateiname = "programm.js";
    const char StartMarke = '\x1d';
    const char EingabeMarke = '\x1e';

    public static readonly CultureInfo Deutsch = CultureInfo.GetCultureInfo("de-DE");

    static readonly SemaphoreSlim Sperre = new(1, 1);

    /// <summary>Startet Node einmal vorab (Dateien in den Cache), damit der erste Klick auf „Ausführen“ schneller geht.</summary>
    public static void Vorwaermen()
    {
        try { AusfuehrenAsync("// bereit\n").Wait(TimeSpan.FromSeconds(20)); } catch { /* egal */ }
    }

    public static string NodeVersion => NodeUmgebung.Version();

    /// <summary>Prüft nur die Syntax (ohne Ausführen).</summary>
    public static async Task<IReadOnlyList<CompilerMeldung>> SyntaxPruefenAsync(string code, CancellationToken ct = default)
    {
        var si = NodeUmgebung.StartInfo(Path.GetTempPath(), Path.Combine(NodeUmgebung.SkriptOrdner(), "ausfuehren.js"), "--syntax");
        using var p = Process.Start(si)!;
        await p.StandardInput.WriteAsync(code ?? "");
        p.StandardInput.Close();
        string json = await p.StandardOutput.ReadToEndAsync(ct);
        await p.WaitForExitAsync(ct);
        var liste = new List<CompilerMeldung>();
        using var doc = JsonDocument.Parse(json.Trim().Length > 0 ? json : "[]");
        foreach (var e in doc.RootElement.EnumerateArray())
            liste.Add(SyntaxMeldung(e.GetProperty("typ").GetString() ?? "SyntaxError", e.GetProperty("text").GetString() ?? "", e.GetProperty("zeile").GetInt32(), e.GetProperty("spalte").GetInt32()));
        return liste;
    }

    internal static CompilerMeldung SyntaxMeldung(string typ, string text, int zeile, int spalte) =>
        new(zeile, Math.Max(spalte, zeile > 0 ? 1 : 0), typ, Hinweise.SyntaxText(typ, text), Hinweise.FuerSyntaxFehler(typ, text));

    public static Task<Laufergebnis> AusfuehrenAsync(string code, Laufoptionen? optionen = null)
    {
        optionen ??= new Laufoptionen();
        var o = optionen;
        return Task.Run(async () =>
        {
            if (!NodeUmgebung.Vorhanden)
                return new Laufergebnis { Ausgang = Ausgang.Kompilierfehler, Meldungen = new[] { new CompilerMeldung(0, 0, "NODE", NodeUmgebung.FehltText, null) } };
            try { await Sperre.WaitAsync(o.Abbruch).ConfigureAwait(false); }
            catch (OperationCanceledException) { return new Laufergebnis { Ausgang = Ausgang.Abgebrochen, FehlerText = "Programm gestoppt." }; }
            try { return Ausfuehren(code ?? "", o); }
            catch (Exception ex) when (ex is IOException or System.ComponentModel.Win32Exception or InvalidOperationException or UnauthorizedAccessException)
            {
                return new Laufergebnis { Ausgang = Ausgang.Kompilierfehler, Meldungen = new[] { new CompilerMeldung(0, 0, "NODE", "Node.js konnte nicht gestartet werden: " + ex.Message, null) } };
            }
            finally { Sperre.Release(); }
        });
    }

    static Laufergebnis Ausfuehren(string code, Laufoptionen o)
    {
        string ordner = Directory.CreateTempSubdirectory("JSLab-Lauf-").FullName;
        try
        {
            string codeDatei = Path.Combine(ordner, Dateiname);
            string ergebnisDatei = Path.Combine(ordner, "ergebnis.json");
            File.WriteAllText(codeDatei, code, new UTF8Encoding(false));
            var si = NodeUmgebung.StartInfo(NodeUmgebung.ArbeitsOrdner(), Path.Combine(NodeUmgebung.SkriptOrdner(), "ausfuehren.js"), codeDatei, ergebnisDatei);
            return Laufen(si, ergebnisDatei, o);
        }
        finally
        {
            try { Directory.Delete(ordner, true); } catch { }
        }
    }

    static Laufergebnis Laufen(ProcessStartInfo si, string ergebnisDatei, Laufoptionen o)
    {
        using var cts = CancellationTokenSource.CreateLinkedTokenSource(o.Abbruch);
        var zeit = new Rechenzeit();
        var schreiber = new AusgabeSchreiber(o.BeiAusgabe, o.BeiLoeschen, o.MaxAusgabeZeichen, () => { try { cts.Cancel(); } catch (ObjectDisposedException) { } });
        var vorab = new Queue<string>(o.Eingabe);
        bool eingabeAufgebraucht = false;
        bool gestartet = false;
        var dauer = new Stopwatch();
        var fehlerText = new StringBuilder();

        using var p = new Process { StartInfo = si };
        p.Start();
        // stderr des Hilfsskripts selbst (z. B. wenn Python gar nicht startet) – Ausgaben des Nutzers gehen über stdout.
        var stderrTask = Task.Run(() => { try { fehlerText.Append(p.StandardError.ReadToEnd()); } catch { } });

        // Eingaben laufen über einen eigenen Thread, damit das Lesen der Ausgabe nie blockiert.
        void EingabeLiefern()
        {
            string? zeile = null;
            if (vorab.Count > 0) zeile = vorab.Dequeue();
            else if (o.InteraktiveEingabe != null)
            {
                zeit.Pause();
                try { zeile = o.InteraktiveEingabe(cts.Token); }
                catch (OperationCanceledException) { zeile = null; }
                finally { zeit.Weiter(); }
            }
            try
            {
                if (zeile == null)
                {
                    eingabeAufgebraucht = true;
                    p.StandardInput.Close();
                }
                else
                {
                    p.StandardInput.Write(zeile + "\n");
                    p.StandardInput.Flush();
                }
            }
            catch (IOException) { }
            catch (ObjectDisposedException) { }
            catch (InvalidOperationException) { }
        }

        var leser = new Thread(() =>
        {
            var puffer = new char[4096];
            var sb = new StringBuilder();
            try
            {
                int n;
                while ((n = p.StandardOutput.Read(puffer, 0, puffer.Length)) > 0)
                {
                    for (int i = 0; i < n; i++)
                    {
                        char c = puffer[i];
                        if (c == StartMarke)
                        {
                            if (!gestartet)
                            {
                                gestartet = true;
                                zeit.Start();
                                dauer.Start();
                                o.BeiStart?.Invoke();
                            }
                            continue;
                        }
                        if (c == EingabeMarke)
                        {
                            if (sb.Length > 0) { schreiber.Write(sb.ToString()); sb.Clear(); }
                            EingabeLiefern();
                            continue;
                        }
                        sb.Append(c);
                    }
                    if (sb.Length > 0) { schreiber.Write(sb.ToString()); sb.Clear(); }
                }
            }
            catch (IOException) { }
            catch (ObjectDisposedException) { }
        }) { IsBackground = true, Name = "Node-Ausgabe" };
        leser.Start();

        bool zeitUeberschritten = false;
        while (!p.WaitForExit(20))
        {
            if (!zeitUeberschritten && gestartet && zeit.Vergangen > o.Zeitlimit)
            {
                zeitUeberschritten = true;
                cts.Cancel();
            }
            if (cts.IsCancellationRequested)
            {
                Beenden(p);
                break;
            }
        }
        p.WaitForExit(3000);
        leser.Join(2000);
        stderrTask.Wait(1000);
        schreiber.Schliessen();
        dauer.Stop();

        string ausgabe = schreiber.Text;
        if (schreiber.LimitErreicht)
            return new Laufergebnis
            {
                Ausgang = Ausgang.ZuVielAusgabe, Ausgabe = ausgabe, Dauer = dauer.Elapsed,
                FehlerText = $"Dein Programm hat sehr viel ausgegeben (über {o.MaxAusgabeZeichen:N0} Zeichen) und wurde gestoppt.",
                Tipp = "Vielleicht eine Endlosschleife? Prüfe, ob sich die Bedingung deiner Schleife irgendwann ändert.",
            };
        if (zeitUeberschritten)
            return new Laufergebnis
            {
                Ausgang = Ausgang.Zeitueberschreitung, Ausgabe = ausgabe, Dauer = dauer.Elapsed,
                FehlerText = $"Dein Programm lief länger als {o.Zeitlimit.TotalSeconds:0} Sekunden und wurde gestoppt.",
                Tipp = "Wahrscheinlich eine Endlosschleife: Ändert sich die Bedingung deiner Schleife irgendwann? Hast du z. B. zahl = zahl + 1 vergessen?",
            };
        if (o.Abbruch.IsCancellationRequested)
            return new Laufergebnis { Ausgang = Ausgang.Abgebrochen, Ausgabe = ausgabe, Dauer = dauer.Elapsed, FehlerText = "Programm gestoppt." };

        return ErgebnisLesen(ergebnisDatei, ausgabe, dauer.Elapsed, eingabeAufgebraucht, fehlerText.ToString(), p.HasExited ? p.ExitCode : -1);
    }

    static void Beenden(Process p)
    {
        try { if (!p.HasExited) p.Kill(entireProcessTree: true); }
        catch (InvalidOperationException) { }
        catch (System.ComponentModel.Win32Exception) { }
        catch (NotSupportedException) { }
    }

    internal static Laufergebnis ErgebnisLesen(string ergebnisDatei, string ausgabe, TimeSpan dauer, bool eingabeAufgebraucht, string stderr, int exitCode)
    {
        if (!File.Exists(ergebnisDatei))
        {
            string grund = string.IsNullOrWhiteSpace(stderr) ? $"Node.js wurde unerwartet beendet (Exitcode {exitCode})." : stderr.Trim();
            return new Laufergebnis { Ausgang = Ausgang.Laufzeitfehler, Ausgabe = ausgabe, Dauer = dauer, FehlerText = grund, FehlerTyp = "Abbruch" };
        }
        using var doc = JsonDocument.Parse(File.ReadAllText(ergebnisDatei));
        var r = doc.RootElement;
        string art = r.GetProperty("art").GetString() ?? "ok";
        var warnungen = new List<CompilerMeldung>();
        if (r.TryGetProperty("warnungen", out var w) && w.ValueKind == JsonValueKind.Array)
            foreach (var x in w.EnumerateArray())
                warnungen.Add(new CompilerMeldung(x.GetProperty("zeile").GetInt32(), 1, x.GetProperty("typ").GetString() ?? "Warning",
                    x.GetProperty("text").GetString() ?? "", Hinweise.FuerWarnung(x.GetProperty("text").GetString() ?? ""), true));

        switch (art)
        {
            case "syntax":
            {
                int zeile = r.TryGetProperty("zeile", out var z) && z.ValueKind == JsonValueKind.Number ? z.GetInt32() : 0;
                int spalte = r.TryGetProperty("spalte", out var s) && s.ValueKind == JsonValueKind.Number ? s.GetInt32() : 0;
                var m = SyntaxMeldung(r.GetProperty("typ").GetString() ?? "SyntaxError", r.GetProperty("text").GetString() ?? "", zeile, spalte);
                return new Laufergebnis { Ausgang = Ausgang.Kompilierfehler, Meldungen = new[] { m }, Dauer = dauer };
            }
            case "fehler":
            {
                string typ = r.GetProperty("typ").GetString() ?? "Exception";
                string text = r.GetProperty("text").GetString() ?? "";
                int? zeile = r.TryGetProperty("zeile", out var z) && z.ValueKind == JsonValueKind.Number ? z.GetInt32() : null;
                string traceback = r.TryGetProperty("traceback", out var tb) ? tb.GetString() ?? "" : "";
                bool eof = typ == "EOFError" && eingabeAufgebraucht;
                var (deutsch, tipp) = Hinweise.FuerLaufzeitFehler(typ, text, eof);
                return new Laufergebnis
                {
                    Ausgang = Ausgang.Laufzeitfehler, Ausgabe = ausgabe, Meldungen = warnungen, Dauer = dauer,
                    FehlerText = deutsch, Tipp = tipp, FehlerTyp = typ, FehlerZeile = zeile, Traceback = traceback,
                    EingabeAufgebraucht = eingabeAufgebraucht,
                };
            }
            default:
                return new Laufergebnis { Ausgang = Ausgang.Erfolg, Ausgabe = ausgabe, Meldungen = warnungen, Dauer = dauer, EingabeAufgebraucht = eingabeAufgebraucht };
        }
    }
}
