using System.Text;
using System.Text.RegularExpressions;
using JSLab.Engine;
using Xunit;
using Xunit.Abstractions;

namespace JSLab.Tests;

/// <summary>
/// Der JavaScript-Kurs (27 Lektionen in 5 Stufen). Regeln von Willi: 8 Übungen je Lektion, Startcode ohne Lösungszeile
/// (nur „// Schreib hier deinen Code“), Musterlösung besteht die eigene Prüfung, Startcode nicht.
/// </summary>
public class LektionenTests
{
    readonly ITestOutputHelper log;
    public LektionenTests(ITestOutputHelper log) => this.log = log;

    static readonly Kurs Kurs = KursLader.Laden();
    /// <summary>Abgetippte Zeilen als JavaScript mit echten Zeichen (kein \u0027 o. Ä.), so wie ein Mensch sie tippen würde.</summary>
    static readonly System.Text.Json.JsonSerializerOptions OhneEscape = new() { Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping };

    public static IEnumerable<object[]> AlleAufgaben() =>
        Kurs.Lektionen.SelectMany(l => l.Aufgaben.Select(a => new object[] { a.Id }));

    static Aufgabe Finde(string id) => Kurs.Lektionen.SelectMany(l => l.Aufgaben).Single(a => a.Id == id);

    [Fact]
    public void Kurs_ist_vollstaendig()
    {
        Assert.Equal(27, Kurs.Lektionen.Count);
        Assert.Equal(5, Kurs.Stufen.Count);
        Assert.True(Kurs.Begriffe.Count >= 50);
        Assert.All(Kurs.Stufen, s => Assert.Contains(Kurs.Lektionen, l => l.Stufe == s.Nummer));
        foreach (var l in Kurs.Lektionen)
        {
            Assert.False(string.IsNullOrWhiteSpace(l.Erklaerung), l.Id);
            Assert.False(string.IsNullOrWhiteSpace(l.Beispiel), l.Id);
            Assert.Equal(8, l.Aufgaben.Count);
            Assert.True(l.Quiz.Count >= 3, l.Id + " Quiz");
            Assert.Contains(Kurs.Stufen, s => s.Nummer == l.Stufe);
            foreach (var q in l.Quiz) Assert.InRange(q.Richtig, 0, q.Antworten.Count - 1);
            foreach (var a in l.Aufgaben)
            {
                Assert.NotEmpty(a.Tests);
                Assert.False(string.IsNullOrWhiteSpace(a.Tipp), a.Id + " Tipp");
            }
        }
        Assert.Equal(Kurs.Lektionen.Count, Kurs.Lektionen.Select(l => l.Id).Distinct().Count());
        Assert.Equal(Kurs.Lektionen.Sum(l => l.Aufgaben.Count), Kurs.Lektionen.SelectMany(l => l.Aufgaben).Select(a => a.Id).Distinct().Count());
    }

    [Fact]
    public void Lektion_1_ist_der_JavaScript_Einstieg()
    {
        var l = Kurs.Lektionen[0];
        Assert.Equal("l01", l.Id);
        Assert.Contains("console.log", l.Beispiel);
        Assert.DoesNotContain("Console", l.Erklaerung + l.Beispiel);
        Assert.DoesNotContain(";", l.Beispiel.Split('\n').Where(z => !z.TrimStart().StartsWith("//")).Select(z => Regex.Replace(z, "\"[^\"]*\"|'[^']*'|`[^`]*`", "")).Aggregate("", (x, y) => x + y));
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public void Startcode_ist_nur_der_Kommentar(string id)
    {
        var a = Finde(id);
        Assert.Equal("// Schreib hier deinen Code", a.Startcode.Trim());
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public void Startcode_enthaelt_keine_Zeile_der_Loesung(string id)
    {
        var a = Finde(id);
        var loesung = a.Loesung.Split('\n').Select(z => z.Trim()).Where(z => z.Length > 0 && !z.StartsWith("//")).ToHashSet();
        foreach (var z in a.Startcode.Split('\n').Select(z => z.Trim()).Where(z => z.Length > 0))
            Assert.DoesNotContain(z, loesung);
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Musterloesung_besteht_eigene_Pruefung(string id)
    {
        var a = Finde(id);
        var r = await AufgabenPruefer.PruefenAsync(a, a.Loesung);
        if (!r.Bestanden)
        {
            log.WriteLine(r.Titel + "\n" + r.Details);
            foreach (var m in r.Lauf?.Meldungen ?? Array.Empty<CompilerMeldung>()) log.WriteLine(m.Anzeige);
            log.WriteLine("Ausgabe:\n" + r.TatsaechlicheAusgabe);
        }
        Assert.True(r.Bestanden, $"{id}: {r.Titel} – {r.Details}");
        Assert.DoesNotContain("Hinweis zum Code", r.Details);
        Assert.NotNull(r.Lauf);
        var letzter = a.Tests[^1];
        Assert.True(
            AufgabenPruefer.Vergleichen(letzter.Erwartet, r.Lauf!.Ausgabe, a.Vergleich == "lenient").Gleich,
            $"{id}: die zurückgegebene Ausgabe passt nicht zum letzten Test.\n{r.Lauf.Ausgabe}");
    }

    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Startcode_besteht_nicht(string id)
    {
        var a = Finde(id);
        var r = await AufgabenPruefer.PruefenAsync(a, a.Startcode);
        Assert.False(r.Bestanden, id + ": der Startcode darf die Aufgabe noch nicht lösen");
        Assert.NotEqual(Ausgang.Kompilierfehler, r.Lauf?.Ausgang);   // der Startcode selbst ist gültiges JavaScript
    }

    /// <summary>Wer die erwartete Ausgabe nur abtippt, obwohl gerechnet werden soll, besteht nicht. Bei mehreren Tests
    /// (verschiedene Eingaben) reicht eine abgetippte Ausgabe ohnehin nicht; nur reine Ausgabe-Aufgaben ohne Anforderung
    /// (genau ein Test) dürfen damit bestehen.</summary>
    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Abgetippte_Ausgabe_besteht_nur_ohne_Rechen_Anforderung(string id)
    {
        var a = Finde(id);
        var zeilen = AufgabenPruefer.Zeilen(a.Tests[^1].Erwartet);
        string abgetippt = string.Join("\n", zeilen.Select(z => "console.log(" + System.Text.Json.JsonSerializer.Serialize(z, OhneEscape) + ")")) + "\n";
        var r = await AufgabenPruefer.PruefenAsync(a, abgetippt);
        if (a.Anforderungen.Count > 0 || a.Tests.Count > 1) Assert.False(r.Bestanden, id + ": reines Abtippen darf nicht reichen");
        else Assert.True(r.Bestanden, id + ": " + r.Details);
    }

    /// <summary>Zu jeder Aufgabe stehen im JSON sinnvolle andere Lösungswege („alternatives“, die bestehen müssen)
    /// und typische Fehler („wrong“, die durchfallen müssen). So bleibt die Prüfung tolerant, aber nicht zu tolerant.</summary>
    [Theory]
    [MemberData(nameof(AlleAufgaben))]
    public async Task Alternativen_bestehen_und_Fehler_fallen_durch(string id)
    {
        var a = Finde(id);
        var (alternativen, falsche) = KursRoh.Varianten(KursRoh.Lektionen(), id);
        foreach (var code in alternativen)
        {
            var r = await AufgabenPruefer.PruefenAsync(a, code);
            Assert.True(r.Bestanden, $"{id}: Alternative wird abgelehnt – {r.Titel} {r.Details}\n{code}\nAusgabe:\n{r.TatsaechlicheAusgabe}");
        }
        foreach (var code in falsche)
        {
            var r = await AufgabenPruefer.PruefenAsync(a, code);
            Assert.False(r.Bestanden, $"{id}: falsche Lösung wird akzeptiert\n{code}");
        }
    }

    /// <summary>Keine fest abgetippte Ausgabe eines Tests darf alle anderen Tests bestehen (z. B. „ungültig“ endet auf
    /// „gültig“, oder eine lange Ausgabe enthält die kürzeren). Gilt für Lektionen und freie Aufgaben.</summary>
    [Fact]
    public void Tests_einer_Aufgabe_sind_unterscheidbar()
    {
        var fehler = new List<string>();
        foreach (var a in Kurs.Lektionen.SelectMany(l => l.Aufgaben).Concat(FreieAufgabenLader.Laden().Alle))
        {
            if (a.Tests.Select(t => t.Erwartet.Trim()).Distinct().Count() < 2) continue;
            bool lenient = a.Vergleich == "lenient";
            bool gk = AufgabenPruefer.GrossKleinWichtig(a), sz = AufgabenPruefer.SatzzeichenWichtig(a);
            foreach (var kandidat in a.Tests)
                if (a.Tests.All(t => AufgabenPruefer.Vergleichen(t.Erwartet, kandidat.Erwartet, lenient, gk, sz).Gleich))
                    fehler.Add($"{a.Id}: die Ausgabe zu Eingabe «{string.Join(" | ", kandidat.Eingabe)}» besteht alle Tests");
        }
        Assert.True(fehler.Count == 0, string.Join(Environment.NewLine, fehler));
    }

    [Fact]
    public void Viele_Aufgaben_haben_Alternativen()
    {
        var roh = KursRoh.Lektionen();
        foreach (var l in Kurs.Lektionen)
            Assert.True(l.Aufgaben.Sum(a => KursRoh.Varianten(roh, a.Id).Alternativen.Count) >= 2, l.Id + ": zu wenige Alternativen");
    }

    [Fact]
    public async Task Alle_Beispiele_laufen_fehlerfrei()
    {
        foreach (var l in Kurs.Lektionen)
        {
            var r = await CodeAusfuehrer.AusfuehrenAsync(l.Beispiel, new Laufoptionen { Eingabe = l.BeispielEingabe, Zeitlimit = TimeSpan.FromSeconds(5) });
            Assert.True(r.Erfolgreich, $"{l.Id}: {r.Ausgang} {r.FehlerText} {string.Join("; ", r.Meldungen.Select(m => m.Anzeige))}");
        }
    }

    [Fact]
    public void Json_ist_valide_und_mit_echten_Umlauten()
    {
        using var s = typeof(KursLader).Assembly.GetManifestResourceStream(KursLader.RessourcenName)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        string json = r.ReadToEnd();
        using var _ = System.Text.Json.JsonDocument.Parse(json);
        Assert.DoesNotContain("Uebung", json);
        Assert.DoesNotContain("fuer ", json);
    }
}
