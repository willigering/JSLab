using System.Diagnostics;
using System.Text.Json;
using System.Text.Json.Nodes;

namespace JSLab.Engine;

/// <summary>Art eines Vorschlags (für Symbol und deutschen Kurztext in der Liste).</summary>
public enum VorschlagArt
{
    Funktion, Methode, Eigenschaft, Klasse, Modul, Variable, Parameter, Schluesselwort, Codeausschnitt, Sonstiges,
}

/// <summary>Ein einzelner Vorschlag der Autovervollständigung.</summary>
public sealed class Vorschlag
{
    internal Vorschlag(string name, string jediTyp, bool eigen, bool attribut, VervollstaendigungsListe liste)
    {
        Liste = liste;
        Anzeige = name;
        FilterText = name;
        Einfuegen = name;
        Eigen = eigen;
        Art = jediTyp switch
        {
            "function" => attribut ? VorschlagArt.Methode : VorschlagArt.Funktion,
            "class" => VorschlagArt.Klasse,
            "module" => VorschlagArt.Modul,
            "param" => VorschlagArt.Parameter,
            "keyword" => VorschlagArt.Schluesselwort,
            "property" => VorschlagArt.Eigenschaft,
            "statement" or "instance" => attribut ? VorschlagArt.Eigenschaft : VorschlagArt.Variable,
            _ => VorschlagArt.Sonstiges,
        };
    }

    /// <summary>Vorschlag für einen Codeausschnitt (pr, for, def …): Übernehmen fügt das Kürzel ein, Tab erweitert es.</summary>
    internal Vorschlag(Codeausschnitt ausschnitt, VervollstaendigungsListe liste)
    {
        Ausschnitt = ausschnitt;
        Liste = liste;
        Anzeige = ausschnitt.Kuerzel;
        FilterText = ausschnitt.Kuerzel;
        Art = VorschlagArt.Codeausschnitt;
        Einfuegen = ausschnitt.Kuerzel;
    }

    /// <summary>Gesetzt, wenn dieser Vorschlag ein Codeausschnitt ist.</summary>
    public Codeausschnitt? Ausschnitt { get; }
    /// <summary>Sortierschlüssel (alphabetisch wie in Visual Studio).</summary>
    public string SortText => FilterText;
    internal VervollstaendigungsListe Liste { get; }

    public string Anzeige { get; }
    public string FilterText { get; }
    /// <summary>Text, der beim Übernehmen eingefügt wird (ohne Klammern).</summary>
    public string Einfuegen { get; }
    public VorschlagArt Art { get; }
    /// <summary>Im eigenen Code definiert (Variable, Funktion, Klasse des Nutzers).</summary>
    public bool Eigen { get; }

    public string ArtText => Art switch
    {
        VorschlagArt.Funktion => Eigen ? "eigene Funktion" : "Funktion",
        VorschlagArt.Methode => "Methode",
        VorschlagArt.Eigenschaft => "Attribut",
        VorschlagArt.Klasse => Eigen ? "eigene Klasse" : "Klasse",
        VorschlagArt.Modul => "Modul",
        VorschlagArt.Variable => Eigen ? "eigene Variable" : "Variable",
        VorschlagArt.Parameter => "Parameter",
        VorschlagArt.Schluesselwort => "Schlüsselwort",
        VorschlagArt.Codeausschnitt => "Ausschnitt",
        _ => "",
    };

    /// <summary>Signatur/Beschreibung (Quickinfo), z. B. „print(*values, sep=' ', …)“ plus erste Zeile der Hilfe.</summary>
    public Task<string> BeschreibungAsync(CancellationToken abbruch = default) => Liste.BeschreibungAsync(this, abbruch);

    public override string ToString() => Anzeige;
}

/// <summary>Sichtbare Einträge (alphabetisch) und die Vorauswahl nach dem Filtern.</summary>
public sealed record Filterergebnis(IReadOnlyList<Vorschlag> Sichtbar, Vorschlag? Auswahl);

/// <summary>Ergebnis einer Anfrage: Vorschläge und der Textbereich, den sie ersetzen.</summary>
public sealed class VervollstaendigungsListe
{
    readonly string code;
    readonly int zeile, spalte;
    readonly Vervollstaendigung quelle;

    internal VervollstaendigungsListe(Vervollstaendigung quelle, string code, int start, int laenge, int zeile, int spalte,
        IEnumerable<(string Name, string Typ, bool Eigen)> eintraege, bool attribut, bool mitAusschnitten, bool vorschlagsmodus)
    {
        this.quelle = quelle;
        this.code = code;
        this.zeile = zeile;
        this.spalte = spalte;
        Start = start;
        Laenge = laenge;
        var alle = new List<Vorschlag>();
        var namen = new HashSet<string>();
        foreach (var (name, typ, eigen) in eintraege)
            if (namen.Add(name)) alle.Add(new Vorschlag(name, typ, eigen, attribut, this));
        if (mitAusschnitten)
            foreach (var a in Codeausschnitte.Alle)
                if (!namen.Contains(a.Kuerzel) || !alle.Any(v => v.FilterText == a.Kuerzel && v.Art == VorschlagArt.Schluesselwort))
                    alle.Add(new Vorschlag(a, this));
        // Wie IntelliSense in Visual Studio: eine alphabetische Liste (Groß/klein egal), Ausschnitte einsortiert.
        Vorschlaege = alle.Select((v, i) => (v, i))
            .OrderBy(t => t.v.SortText, StringComparer.OrdinalIgnoreCase)
            .ThenBy(t => t.v.SortText, StringComparer.Ordinal).ThenBy(t => t.i)
            .Select(t => t.v).ToList();
        Vorschlagsmodus = vorschlagsmodus;
    }

    /// <summary>Beginn des Wortes, das ersetzt wird (z. B. direkt hinter dem Punkt).</summary>
    public int Start { get; }
    public int Laenge { get; }
    public IReadOnlyList<Vorschlag> Vorschlaege { get; }
    /// <summary>True, wenn hier eher etwas Neues getippt wird (z. B. Name hinter def/class/for/as) – dann übernimmt Enter nicht automatisch.</summary>
    public bool Vorschlagsmodus { get; }

    /// <summary>Unterstrich-Namen (__init__, _intern) nur zeigen, wenn der Nutzer selbst „_“ tippt – wie bei Pylance.</summary>
    static bool Sichtbar(Vorschlag v, string getippt) => !v.FilterText.StartsWith('_') || getippt.StartsWith('_');

    /// <summary>
    /// Filtert wie Visual Studio beim Tippen: sichtbar bleibt alles, was als Präfix, CamelCase-/Wortteil-Kürzel
    /// (ip → is_prime, sw → startswith) oder Wortanfang im Inneren (prime → is_prime) passt – in alphabetischer Reihenfolge.
    /// Vorauswahl: beste Trefferart, bei Gleichstand der zuletzt übernommene, dann ein eigener Name (Variable, Funktion …),
    /// sonst der kürzeste Eintrag.
    /// Ein Codeausschnitt, dessen Kürzel genau getippt wurde (pr …), gewinnt – außer ein Schlüsselwort heißt genauso.
    /// </summary>
    public Filterergebnis Filtern(string getippt)
    {
        getippt ??= "";
        if (getippt.Length == 0)
        {
            var liste = Vorschlaege.Where(v => Sichtbar(v, "")).ToList();
            var vor = Vervollstaendigung.ZuletztBenutzter(liste) ?? liste.FirstOrDefault();
            return new Filterergebnis(liste, vor);
        }
        var raenge = Vorschlaege.Where(v => Sichtbar(v, getippt))
            .Select(v => (v, r: Trefferart(v.FilterText, getippt))).Where(t => t.r != null).ToList();
        int grenze = raenge.Any(t => t.r <= 4) ? 4 : int.MaxValue;
        var sichtbar = raenge.Where(t => t.r <= grenze).Select(t => t.v).ToList();
        if (sichtbar.Count == 0) return new Filterergebnis(sichtbar, null);

        var normal = sichtbar.Where(v => v.Ausschnitt == null).ToList();
        Vorschlag? auswahl = null;
        if (normal.Count > 0)
        {
            int bestRang = normal.Min(v => Trefferart(v.FilterText, getippt)!.Value);
            var gleich = normal.Where(v => Trefferart(v.FilterText, getippt) == bestRang).ToList();
            auswahl = Vervollstaendigung.ZuletztBenutzter(gleich)
                      ?? gleich.OrderByDescending(v => v.Eigen)          // eigene Variablen/Funktionen zuerst (wie VS bei lokalen Namen)
                               .ThenBy(v => v.FilterText.Length).ThenBy(v => v.SortText, StringComparer.OrdinalIgnoreCase).First();
        }
        var ausschnitt = sichtbar.FirstOrDefault(v => v.Ausschnitt != null && string.Equals(v.FilterText, getippt, StringComparison.OrdinalIgnoreCase));
        if (ausschnitt != null && (auswahl == null || !string.Equals(auswahl.FilterText, getippt, StringComparison.OrdinalIgnoreCase)))
            auswahl = ausschnitt;
        auswahl ??= sichtbar.OrderBy(v => Trefferart(v.FilterText, getippt)).First();
        return new Filterergebnis(sichtbar, auswahl);
    }

    /// <summary>
    /// Trefferart wie beim Visual-Studio-Filter (kleiner = besser), null = passt nicht:
    /// 0 exakt, 1 exakt ohne Groß/klein, 2 Präfix, 3 Präfix ohne Groß/klein, 4 Kürzel aus Wortanfängen ab Anfang
    /// (snake_case und CamelCase: ip → is_prime, SB → StringBuilder), 5 Wortanfang im Inneren (prime → is_prime),
    /// 6 Kürzel ab einem inneren Wortteil.
    /// </summary>
    public static int? Trefferart(string kandidat, string muster)
    {
        if (string.IsNullOrEmpty(muster)) return 0;
        if (string.IsNullOrEmpty(kandidat)) return null;
        if (kandidat == muster) return 0;
        if (string.Equals(kandidat, muster, StringComparison.OrdinalIgnoreCase)) return 1;
        if (kandidat.StartsWith(muster, StringComparison.Ordinal)) return 2;
        if (kandidat.StartsWith(muster, StringComparison.OrdinalIgnoreCase)) return 3;
        var anfaenge = Wortanfaenge(kandidat);
        if (CamelCase(kandidat, muster, 0, 0, anfaenge)) return 4;
        foreach (int a in anfaenge)
            if (a > 0 && string.Compare(kandidat, a, muster, 0, muster.Length, StringComparison.OrdinalIgnoreCase) == 0) return 5;
        foreach (int a in anfaenge)
            if (a > 0 && CamelCase(kandidat, muster, a, 0, anfaenge)) return 6;
        return null;
    }

    /// <summary>Positionen, an denen ein Wortteil beginnt: Anfang, Großbuchstabe nach Kleinbuchstabe/Ziffer, Zeichen nach _ .</summary>
    static List<int> Wortanfaenge(string s)
    {
        var l = new List<int>();
        for (int i = 0; i < s.Length; i++)
        {
            if (!char.IsLetterOrDigit(s[i])) continue;
            if (i == 0 || !char.IsLetterOrDigit(s[i - 1])
                || (char.IsUpper(s[i]) && !char.IsUpper(s[i - 1]))
                || (char.IsUpper(s[i]) && i + 1 < s.Length && char.IsLower(s[i + 1]) && char.IsUpper(s[i - 1])))
                l.Add(i);
        }
        return l;
    }

    static bool CamelCase(string k, string muster, int pos, int m, List<int> anfaenge)
    {
        if (m == muster.Length) return true;
        if (pos >= k.Length || char.ToLowerInvariant(k[pos]) != char.ToLowerInvariant(muster[m])) return false;
        if (m + 1 == muster.Length) return true;
        if (pos + 1 < k.Length && !anfaenge.Contains(pos + 1) && CamelCase(k, muster, pos + 1, m + 1, anfaenge)) return true;
        foreach (int a in anfaenge)
            if (a > pos && CamelCase(k, muster, a, m + 1, anfaenge)) return true;
        return false;
    }

    internal async Task<string> BeschreibungAsync(Vorschlag v, CancellationToken abbruch)
    {
        if (v.Ausschnitt is { } a) return $"Codeausschnitt „{a.Kuerzel}“: {a.Beschreibung}\nTab drücken zum Einfügen.";
        if (v.Art == VorschlagArt.Schluesselwort)
            return Codeausschnitte.Finde(v.Anzeige) is { } gleich
                ? $"Schlüsselwort „{v.Anzeige}“\nTab Tab fügt den Ausschnitt ein: {gleich.Beschreibung}"
                : $"Schlüsselwort „{v.Anzeige}“";
        try { return await quelle.BeschreibenAsync(code, zeile, spalte, v.Anzeige, abbruch).ConfigureAwait(false); }
        catch (OperationCanceledException) { throw; }
        catch { return ""; }
    }
}

/// <summary>
/// Autovervollständigung für Python mit Jedi (läuft im mitgelieferten Python als dauerhafter Hintergrundprozess,
/// JSON-Zeilen über stdin/stdout). Kennt eingebaute Funktionen, Module der Standardbibliothek, Methoden
/// (z. B. nach name.) und die eigenen Variablen, Funktionen und Klassen des Nutzers. Thread-sicher.
/// </summary>
public sealed class Vervollstaendigung : IDisposable
{
    static readonly Lazy<Vervollstaendigung> standard = new(() => new Vervollstaendigung(), LazyThreadSafetyMode.ExecutionAndPublication);
    public static Vervollstaendigung Standard => standard.Value;

    readonly SemaphoreSlim sperre = new(1, 1);
    Process? prozess;
    int naechsteId;
    bool ersteAnfrage = true;

    /// <summary>Startet Jedi vorab, damit der erste Vorschlag schnell erscheint.</summary>
    public static Task VorwaermenAsync() => Task.Run(async () =>
    {
        try { await Standard.VorschlaegeAsync("pr", 2, 'p').ConfigureAwait(false); } catch { }
    });

    static bool IstBezeichner(char c) => char.IsLetterOrDigit(c) || c == '_';

    static readonly string[] NeueNamenNach = { "function", "class", "const", "let", "var", "import", "as" };

    /// <summary>
    /// Vorschläge an Position <paramref name="position"/>. <paramref name="zeichen"/> ist das gerade getippte Zeichen
    /// (z. B. '.') oder null bei Strg+Leertaste. Liefert null, wenn hier nichts vorgeschlagen werden soll
    /// (in einem String oder Kommentar, in einer Zahl …).
    /// </summary>
    public async Task<VervollstaendigungsListe?> VorschlaegeAsync(string code, int position, char? zeichen = null, CancellationToken abbruch = default)
    {
        code ??= "";
        position = Math.Clamp(position, 0, code.Length);
        int start = position;
        while (start > 0 && IstBezeichner(code[start - 1])) start--;
        if (start < position && char.IsDigit(code[start])) return null;            // Zahl, kein Name
        if (JsQuelltext.InStringOderKommentar(code, start)) return null;
        bool attribut = start > 0 && code[start - 1] == '.';
        if (attribut && start > 1 && char.IsDigit(code[start - 2]))
        {
            // 3. → Kommazahl, kein Attribut
            int z = start - 2;
            while (z >= 0 && char.IsDigit(code[z])) z--;
            if (z < 0 || !IstBezeichner(code[z])) return null;
        }
        if (zeichen == '.' && !attribut) return null;

        // Zeile/Spalte (Jedi: Zeile ab 1, Spalte ab 0) am Wortanfang – so liefert Jedi alle Namen, gefiltert wird hier.
        int zeile = 1, zeilenStart = 0;
        for (int i = 0; i < start; i++) if (code[i] == '\n') { zeile++; zeilenStart = i + 1; }
        int spalte = start - zeilenStart;
        string zeilentext = code[zeilenStart..start];
        // Python-Code mit CRLF: Jedi zählt Spalten ohne \r
        string jediCode = code.Replace("\r\n", "\n");
        if (jediCode.Length != code.Length) spalte = zeilentext.Replace("\r", "").Length;

        string vorher = zeilentext.TrimEnd();
        string letztesWort = new string(vorher.Reverse().TakeWhile(IstBezeichner).Reverse().ToArray());
        bool vorschlagsmodus = !attribut && (NeueNamenNach.Contains(letztesWort)
                                             || (letztesWort == "for" && vorher.TrimStart().StartsWith("for")));
        if (!attribut && (letztesWort is "function" or "class" or "const" or "let" or "var")) return null;

        var eintraege = await AnfragenAsync(new JsonObject
        {
            ["cmd"] = "complete", ["code"] = jediCode, ["line"] = zeile, ["column"] = spalte,
        }, abbruch).ConfigureAwait(false);
        var liste = new List<(string, string, bool)>();
        if (eintraege?["items"] is JsonArray items)
            foreach (var it in items)
            {
                string? name = it?["name"]?.GetValue<string>();
                string typ = it?["type"]?.GetValue<string>() ?? "";
                bool eigen = it?["own"]?.GetValue<bool>() ?? false;
                if (!string.IsNullOrEmpty(name)) liste.Add((name, typ, eigen));
            }
        bool ausschnitte = !attribut && Codeausschnitte.AmAnweisungsanfang(code, start);
        if (liste.Count == 0 && !ausschnitte) return null;
        return new VervollstaendigungsListe(this, jediCode, start, position - start, zeile, spalte, liste, attribut, ausschnitte, vorschlagsmodus);
    }

    internal async Task<string> BeschreibenAsync(string code, int zeile, int spalte, string name, CancellationToken abbruch)
    {
        var a = await AnfragenAsync(new JsonObject
        {
            ["cmd"] = "describe", ["code"] = code, ["line"] = zeile, ["column"] = spalte, ["name"] = name,
        }, abbruch).ConfigureAwait(false);
        return a?["text"]?.GetValue<string>() ?? "";
    }

    async Task<JsonObject?> AnfragenAsync(JsonObject anfrage, CancellationToken abbruch)
    {
        await sperre.WaitAsync(abbruch).ConfigureAwait(false);
        try
        {
            for (int versuch = 0; versuch < 2; versuch++)
            {
                var p = Prozess();
                if (p == null) return null;
                int id = ++naechsteId;
                anfrage["id"] = id;
                try
                {
                    await p.StandardInput.WriteLineAsync(anfrage.ToJsonString()).ConfigureAwait(false);
                    await p.StandardInput.FlushAsync().ConfigureAwait(false);
                    using var cts = CancellationTokenSource.CreateLinkedTokenSource(abbruch);
                    cts.CancelAfter(ersteAnfrage ? TimeSpan.FromSeconds(20) : TimeSpan.FromSeconds(6));
                    while (true)
                    {
                        string? zeile = await p.StandardOutput.ReadLineAsync(cts.Token).ConfigureAwait(false);
                        if (zeile == null) throw new IOException("TypeScript-Dienst beendet.");
                        JsonObject? antwort;
                        try { antwort = JsonNode.Parse(zeile) as JsonObject; } catch (JsonException) { continue; }
                        if (antwort?["id"]?.GetValue<int>() != id) continue;      // alte Antwort (abgebrochene Anfrage)
                        ersteAnfrage = false;
                        return antwort["ok"]?.GetValue<bool>() == true ? antwort : null;
                    }
                }
                catch (OperationCanceledException) when (abbruch.IsCancellationRequested) { throw; }
                catch (Exception ex) when (ex is IOException or OperationCanceledException or InvalidOperationException or ObjectDisposedException)
                {
                    Stoppen();       // hängt oder ist abgestürzt → beim nächsten Versuch neu starten
                    if (abbruch.IsCancellationRequested) throw new OperationCanceledException(abbruch);
                }
            }
            return null;
        }
        finally { sperre.Release(); }
    }

    Process? Prozess()
    {
        if (prozess is { HasExited: false }) return prozess;
        Stoppen();
        if (!NodeUmgebung.Vorhanden) return null;
        try
        {
            string ordner = Path.Combine(Path.GetTempPath(), Produkt.DatenOrdner + "-jedi");
            Directory.CreateDirectory(ordner);
            var si = NodeUmgebung.StartInfo(ordner, Path.Combine(NodeUmgebung.SkriptOrdner(), "ts_dienst.js"));
            prozess = Process.Start(si);
            if (prozess != null)
            {
                // stderr leeren, damit Warnungen von Jedi den Prozess nie blockieren
                prozess.ErrorDataReceived += (_, _) => { };
                prozess.BeginErrorReadLine();
            }
            ersteAnfrage = true;
            return prozess;
        }
        catch { prozess = null; return null; }
    }

    void Stoppen()
    {
        var p = prozess;
        prozess = null;
        if (p == null) return;
        try { if (!p.HasExited) p.Kill(entireProcessTree: true); } catch { }
        try { p.Dispose(); } catch { }
    }

    static readonly object mruSperre = new();
    static readonly LinkedList<string> zuletzt = new();

    /// <summary>Merkt sich einen übernommenen Eintrag (wie Visual Studio: bei Gleichstand wird er bevorzugt).</summary>
    public static void Benutzt(Vorschlag v)
    {
        lock (mruSperre)
        {
            zuletzt.Remove(v.FilterText);
            zuletzt.AddFirst(v.FilterText);
            while (zuletzt.Count > 100) zuletzt.RemoveLast();
        }
    }

    /// <summary>Vergisst die zuletzt benutzten Einträge (für Tests).</summary>
    public static void ZuletztVergessen() { lock (mruSperre) zuletzt.Clear(); }

    internal static Vorschlag? ZuletztBenutzter(IReadOnlyList<Vorschlag> kandidaten)
    {
        lock (mruSperre)
        {
            if (zuletzt.Count == 0 || kandidaten.Count == 0) return null;
            Vorschlag? best = null; int bestRang = int.MaxValue;
            foreach (var v in kandidaten)
            {
                int rang = 0;
                foreach (var z in zuletzt) { if (z == v.FilterText) break; rang++; }
                if (rang < zuletzt.Count && rang < bestRang) { best = v; bestRang = rang; }
            }
            return best;
        }
    }

    /// <summary>Beendet den Jedi-Prozess (z. B. beim Schließen der App oder vor einem Update).</summary>
    public void Dispose() => Stoppen();
}
