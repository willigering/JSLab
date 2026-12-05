using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

/// <summary>Die JavaScript-Ausführung: Ausgabe, input(), Syntax- und Laufzeitfehler, Zeitlimit, Abbruch.</summary>
public class MotorTests
{
    [Fact]
    public async Task HalloWelt_wird_ausgegeben()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(\"Hallo, Welt!\")");
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("Hallo, Welt!", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Umlaute_und_Emoji_kommen_unveraendert_an()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(\"Grüße aus Köln – 5 € 🎉\")");
        Assert.Equal("Grüße aus Köln – 5 € 🎉", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Main_Muster_funktioniert()
    {
        string code = "function main() {\n    console.log(\"main läuft\")\n}\n\nmain()\n";
        var r = await CodeAusfuehrer.AusfuehrenAsync(code);
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("main läuft", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Vergessene_Klammer_wird_mit_Zeile_und_Tipp_gemeldet()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(\"a\")\nif (3 > 2\n    console.log(\"b\")\n");
        Assert.Equal(Ausgang.Kompilierfehler, r.Ausgang);
        var m = Assert.Single(r.Meldungen, m => !m.IstWarnung);
        Assert.Equal("SyntaxError", m.Code);
        Assert.Equal(3, m.Zeile);
        Assert.NotNull(m.Tipp);
        Assert.Equal("", r.Ausgabe);
    }

    [Fact]
    public async Task Offener_String_ist_ein_Syntaxfehler()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(\"offen)\n");
        Assert.Equal(Ausgang.Kompilierfehler, r.Ausgang);
        var m = r.Meldungen.First(m => !m.IstWarnung);
        Assert.Equal("SyntaxError", m.Code);
        Assert.NotNull(m.Tipp);
    }

    [Fact]
    public async Task Unbekannter_Name_ist_ein_ReferenceError_mit_Zeile()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("let zahl = 3\n\nconsole.log(Zahl)\n");
        Assert.Equal(Ausgang.Laufzeitfehler, r.Ausgang);
        Assert.Equal("ReferenceError", r.FehlerTyp);
        Assert.Equal(3, r.FehlerZeile);
        Assert.NotNull(r.Tipp);
    }

    [Fact]
    public async Task Traceback_ist_aufgeraeumt()
    {
        string code = "function teile(a, b) {\n    return a.wert / b\n}\n\nconsole.log(\"vorher\")\nconsole.log(teile(null, 2))\n";
        var r = await CodeAusfuehrer.AusfuehrenAsync(code);
        Assert.Equal(Ausgang.Laufzeitfehler, r.Ausgang);
        Assert.Equal("TypeError", r.FehlerTyp);
        Assert.Equal(2, r.FehlerZeile);
        Assert.Equal("vorher", r.Ausgabe.Trim());
        Assert.NotNull(r.Traceback);
        Assert.Contains("Zeile 6", r.Traceback);
        Assert.Contains("Zeile 2, in teile", r.Traceback);
        Assert.Contains("return a.wert / b", r.Traceback);
        Assert.Contains("TypeError: Cannot read properties of null", r.Traceback);
        Assert.DoesNotContain("ausfuehren.js", r.Traceback);
        Assert.DoesNotContain(Path.GetTempPath().TrimEnd(Path.DirectorySeparatorChar), r.Traceback);
        Assert.DoesNotContain("File \"", r.Traceback);
    }

    [Fact]
    public async Task Input_liest_Eingabezeilen()
    {
        string code = "const n = input(\"Name: \")\nconst a = Number(input())\nconsole.log(`Hallo ${n}, bald bist du ${a + 1}!`)\n";
        var r = await CodeAusfuehrer.AusfuehrenAsync(code, new Laufoptionen { Eingabe = new[] { "Anna", "25" } });
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("Name: Hallo Anna, bald bist du 26!", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Interaktive_Eingabe_wird_abgefragt()
    {
        int gefragt = 0;
        var r = await CodeAusfuehrer.AusfuehrenAsync("const s = input()\nconsole.log(s + \"!\")\n",
            new Laufoptionen { InteraktiveEingabe = _ => { gefragt++; return "Hey"; } });
        Assert.Equal(1, gefragt);
        Assert.Equal("Hey!", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Wartezeit_auf_Eingabe_zaehlt_nicht_zum_Zeitlimit()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("const s = input()\nconsole.log(s)\n", new Laufoptionen
        {
            Zeitlimit = TimeSpan.FromSeconds(1),
            InteraktiveEingabe = _ => { Thread.Sleep(1800); return "geduldig"; },
        });
        Assert.Equal(Ausgang.Erfolg, r.Ausgang);
        Assert.Equal("geduldig", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Zu_wenig_Eingabe_gibt_Hinweis()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("const z = Number(input())\n");
        Assert.Equal(Ausgang.Laufzeitfehler, r.Ausgang);
        Assert.Equal("EOFError", r.FehlerTyp);
        Assert.True(r.EingabeAufgebraucht);
    }

    [Fact]
    public async Task Endlosschleife_wird_nach_Zeitlimit_gestoppt()
    {
        var sw = System.Diagnostics.Stopwatch.StartNew();
        var r = await CodeAusfuehrer.AusfuehrenAsync("let i = 0\nwhile (i < 10) {\n    const x = i * 2\n}\n", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(1) });
        Assert.Equal(Ausgang.Zeitueberschreitung, r.Ausgang);
        Assert.True(sw.Elapsed < TimeSpan.FromSeconds(8), "zu langsam gestoppt: " + sw.Elapsed);
    }

    [Fact]
    public async Task Endlose_Ausgabe_wird_gestoppt()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("while (true) {\n    console.log(\"x\")\n}\n", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(5) });
        Assert.True(r.Ausgang is Ausgang.ZuVielAusgabe or Ausgang.Zeitueberschreitung, r.Ausgang.ToString());
    }

    [Fact]
    public async Task Endlose_Rekursion_stuerzt_nicht_ab()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("function f(n) {\n    return f(n + 1)\n}\n\nconsole.log(f(1))\n");
        Assert.Equal(Ausgang.Laufzeitfehler, r.Ausgang);
        Assert.Equal("RangeError", r.FehlerTyp);
        Assert.Equal(2, r.FehlerZeile);
        Assert.True(r.Traceback!.Length < 5000, "Traceback soll kurz bleiben");
    }

    [Fact]
    public async Task Stopp_Knopf_bricht_ab()
    {
        using var cts = new CancellationTokenSource(TimeSpan.FromMilliseconds(800));
        var r = await CodeAusfuehrer.AusfuehrenAsync("while (true) {\n}\n", new Laufoptionen { Zeitlimit = TimeSpan.FromSeconds(30), Abbruch = cts.Token });
        Assert.Equal(Ausgang.Abgebrochen, r.Ausgang);
    }

    [Fact]
    public async Task Stopp_waehrend_input_beendet_das_Programm()
    {
        using var cts = new CancellationTokenSource();
        var r = await CodeAusfuehrer.AusfuehrenAsync("const s = input()\nconsole.log(s)\n", new Laufoptionen
        {
            Abbruch = cts.Token,
            InteraktiveEingabe = t => { cts.Cancel(); t.WaitHandle.WaitOne(2000); return null; },
        });
        Assert.Equal(Ausgang.Abgebrochen, r.Ausgang);
    }

    [Fact]
    public async Task Fehlerausgabe_landet_in_derselben_Konsole()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(\"a\")\nconsole.error(\"b\")\n");
        Assert.Equal("a\nb", AufgabenPruefer.Normalisieren(r.Ausgabe));
    }

    [Fact]
    public async Task JavaScript_schreibt_Zahlen_mit_Punkt()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(3.5)\nconsole.log(7 / 2)\nconsole.log(Math.floor(7 / 2))\n");
        Assert.Equal("3.5\n3.5\n3", AufgabenPruefer.Normalisieren(r.Ausgabe));
    }

    [Fact]
    public async Task Math_und_Zufall_sind_da()
    {
        var r = await CodeAusfuehrer.AusfuehrenAsync("console.log(Math.sqrt(16), Math.floor(Math.random() * 6) + 1 >= 1)\n");
        Assert.Equal("4 true", r.Ausgabe.Trim());
    }

    [Fact]
    public async Task Syntax_pruefen_ohne_Ausfuehren()
    {
        Assert.Empty(await CodeAusfuehrer.SyntaxPruefenAsync("console.log(1)\n"));
        var m = Assert.Single(await CodeAusfuehrer.SyntaxPruefenAsync("console.log(1\n"));
        Assert.Equal(1, m.Zeile);
    }

    // ---------------- Vergleich der Ausgabe (sprachunabhängig, aus SharpLab übernommen) ----------------

    [Fact]
    public void Vergleich_mit_Hinweisen()
    {
        Assert.True(AufgabenPruefer.Vergleichen("A\nB", "A\r\nB  \r\n\r\n", false).Gleich);
        var v = AufgabenPruefer.Vergleichen("Hallo Welt", "hallo welt", false);
        Assert.True(v.Gleich);
        Assert.Contains("Groß", v.Schoenheitshinweis);
        var streng = AufgabenPruefer.Vergleichen("Hallo Welt", "hallo welt", false, grossKleinStreng: true);
        Assert.False(streng.Gleich);
        Assert.Contains("Groß", streng.Erklaerung);
        Assert.True(AufgabenPruefer.Vergleichen("Hallo Anna!", "Wie heißt du? Hallo Anna!", true).Gleich);
    }

    [Fact]
    public void Vergessene_Leerzeichen_sind_kein_Fehler_nur_ein_Hinweis()
    {
        var v = AufgabenPruefer.Vergleichen("Hallo, Welt!", "Hallo,Welt!", false);
        Assert.True(v.Gleich);
        Assert.Contains("Leerzeichen", v.Schoenheitshinweis);
        Assert.True(AufgabenPruefer.Vergleichen("A\nB", "A\n\nB", false).Gleich);
        Assert.False(AufgabenPruefer.Vergleichen("A B", "A\nB", false).Gleich);
        Assert.Null(AufgabenPruefer.Vergleichen("A\nB", "A\nB", false).Schoenheitshinweis);
    }

    [Fact]
    public void Zahlen_und_kurze_Woerter_bleiben_streng()
    {
        Assert.False(AufgabenPruefer.Vergleichen("Level 13", "Level 12", false).Gleich);
        Assert.False(AufgabenPruefer.Vergleichen("gerade", "ungerade", false).Gleich);
        Assert.False(AufgabenPruefer.Vergleichen("True", "False", false).Gleich);
        Assert.False(AufgabenPruefer.Vergleichen("8760", "876", false).Gleich);
        Assert.True(AufgabenPruefer.Vergleichen("Schön, dass du da bist.", "Schön, das du da bist.", false).Gleich);
    }

    [Fact]
    public void Gross_Klein_ist_streng_wenn_die_Aufgabe_es_prueft()
    {
        Assert.True(AufgabenPruefer.GrossKleinWichtig(new Aufgabe { Aufgabentext = "Gib den Namen in Großbuchstaben aus." }));
        Assert.True(AufgabenPruefer.GrossKleinWichtig(new Aufgabe { Loesung = "console.log(name.toUpperCase())" }));
        Assert.False(AufgabenPruefer.GrossKleinWichtig(new Aufgabe { Aufgabentext = "Begrüße den Nutzer." }));
    }

    // ---------------- Prüfung von Aufgaben ----------------

    [Fact]
    public async Task Pruefung_besteht_mit_Schoenheitshinweis()
    {
        var a = new Aufgabe { Id = "x", Titel = "x", Tests = { new Testfall { Erwartet = "Hallo, Welt!" } } };
        var r = await AufgabenPruefer.PruefenAsync(a, "console.log(\"Hallo,Welt!\")");
        Assert.True(r.Bestanden);
        Assert.Contains("Leerzeichen", r.Details);
        var sauber = await AufgabenPruefer.PruefenAsync(a, "console.log(\"Hallo, Welt!\")");
        Assert.True(sauber.Bestanden);
        Assert.DoesNotContain("Leerzeichen", sauber.Details);
    }

    [Fact]
    public async Task Fehlende_Code_Anforderung_ist_nur_ein_Hinweis_wenn_die_Ausgabe_stimmt()
    {
        var a = new Aufgabe
        {
            Id = "x", Titel = "x", Tests = { new Testfall { Erwartet = "1\n2\n3" } },
            Anforderungen = { new Anforderung { Muster = @"\bfor\b", Meldung = "Lass eine Schleife zählen." } },
        };
        var richtig = await AufgabenPruefer.PruefenAsync(a, "let n = 1\nconsole.log(n)\nconsole.log(n + 1)\nconsole.log(n + 2)\n");
        Assert.True(richtig.Bestanden);
        Assert.Contains("Hinweis zum Code", richtig.Details);

        var mitFor = await AufgabenPruefer.PruefenAsync(a, "for (let i = 1; i <= 3; i++) {\n    console.log(i)\n}\n");
        Assert.True(mitFor.Bestanden);
        Assert.DoesNotContain("Hinweis zum Code", mitFor.Details);

        var falsch = await AufgabenPruefer.PruefenAsync(a, "console.log(1)\n");
        Assert.False(falsch.Bestanden);
    }

    [Fact]
    public async Task Nur_eingetippte_Ausgabe_erfuellt_die_Code_Anforderung_nicht()
    {
        var a = new Aufgabe
        {
            Id = "x", Titel = "x", Startcode = "// Schreib hier deinen Code\n", Tests = { new Testfall { Erwartet = "8760" } },
            Anforderungen = { new Anforderung { Muster = @"365\s*\*\s*24", Meldung = "Lass das Programm rechnen." } },
        };
        var getippt = await AufgabenPruefer.PruefenAsync(a, "console.log(\"8760\")\n");
        Assert.False(getippt.Bestanden);
        var getipptZahl = await AufgabenPruefer.PruefenAsync(a, "console.log(8760)\n");
        Assert.False(getipptZahl.Bestanden);
        var kommentar = await AufgabenPruefer.PruefenAsync(a, "// 365 * 24\nconsole.log(8760)\n");
        Assert.False(kommentar.Bestanden);
        var echt = await AufgabenPruefer.PruefenAsync(a, "console.log(365 * 24)\n");
        Assert.True(echt.Bestanden);
    }

    [Fact]
    public async Task Syntaxfehler_bei_der_Pruefung_ist_nicht_bestanden()
    {
        var a = new Aufgabe { Id = "x", Titel = "x", Tests = { new Testfall { Erwartet = "Hallo" } } };
        var r = await AufgabenPruefer.PruefenAsync(a, "console.log(\"Hallo\"\n");
        Assert.False(r.Bestanden);
        Assert.Equal(Ausgang.Kompilierfehler, r.Lauf?.Ausgang);
    }
}
