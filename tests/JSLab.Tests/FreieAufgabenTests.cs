using System.Text;
using System.Text.Json;
using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

/// <summary>
/// Reiter „Freie Aufgaben“: Inhalt des Katalogs (Leicht, Mittel, Schwer) und Status-Logik (Start, Überspringen, Speichern).
/// </summary>
public class FreieAufgabenTests
{
    static readonly FreieAufgabenKatalog Katalog = FreieAufgabenLader.Laden();
    /// <summary>Abgetippte Zeilen als JavaScript mit echten Zeichen (kein \u0027 o. Ä.), so wie ein Mensch sie tippen würde.</summary>
    static readonly System.Text.Json.JsonSerializerOptions OhneEscape = new() { Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping };

    static string RohJson()
    {
        using var s = typeof(FreieAufgabenLader).Assembly.GetManifestResourceStream(FreieAufgabenLader.RessourcenName)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        return r.ReadToEnd();
    }

    public static IEnumerable<object[]> AlleFreien() => Katalog.Alle.Select(a => new object[] { a.Id });
    static Aufgabe Finde(string id) => Katalog.Alle.Single(a => a.Id == id);

    [Fact]
    public void Katalog_hat_drei_Stufen_mit_vielen_Aufgaben()
    {
        using var _ = JsonDocument.Parse(RohJson());
        Assert.Equal(new[] { "leicht", "mittel", "schwer" }, Katalog.Stufen.Select(s => s.Id));
        var praefix = new Dictionary<string, string> { ["leicht"] = "fl", ["mittel"] = "fm", ["schwer"] = "fs" };
        foreach (var s in Katalog.Stufen)
        {
            Assert.True(s.Aufgaben.Count >= 12, s.Id + ": mindestens so viele wie in SharpLab");
            Assert.False(string.IsNullOrWhiteSpace(s.Beschreibung));
            foreach (var a in s.Aufgaben)
            {
                Assert.StartsWith(praefix[s.Id], a.Id);
                Assert.False(string.IsNullOrWhiteSpace(a.Thema), a.Id + " Thema");
                Assert.False(string.IsNullOrWhiteSpace(a.Tipp), a.Id + " Tipp");
                Assert.NotEmpty(a.Tests);
            }
        }
        Assert.Equal(Katalog.Alle.Count(), Katalog.Alle.Select(a => a.Id).Distinct().Count());
        var lektionsIds = KursLader.Laden().Lektionen.SelectMany(l => l.Aufgaben).Select(a => a.Id).ToHashSet();
        Assert.DoesNotContain(Katalog.Alle, a => lektionsIds.Contains(a.Id));
    }

    [Theory]
    [MemberData(nameof(AlleFreien))]
    public async Task Freie_Aufgabe_ist_sauber(string id)
    {
        var a = Finde(id);
        Assert.Equal("// Schreib hier deinen Code", a.Startcode.Trim());
        var r = await AufgabenPruefer.PruefenAsync(a, a.Loesung);
        Assert.True(r.Bestanden, $"{id}: {r.Titel} – {r.Details}\n{r.TatsaechlicheAusgabe}");
        Assert.DoesNotContain("Hinweis zum Code", r.Details);
        Assert.False((await AufgabenPruefer.PruefenAsync(a, a.Startcode)).Bestanden, id + ": Startcode darf nicht bestehen");
        if (a.Tests.Count > 1 || a.Anforderungen.Count > 0)
        {
            var abgetippt = string.Join("\n", AufgabenPruefer.Zeilen(a.Tests[^1].Erwartet).Select(z => "console.log(" + JsonSerializer.Serialize(z, OhneEscape) + ")")) + "\n";
            Assert.False((await AufgabenPruefer.PruefenAsync(a, abgetippt)).Bestanden, id + ": reines Abtippen darf nicht reichen");
        }
        var (alternativen, falsche) = KursRoh.Varianten(KursRoh.Freie(), id);
        foreach (var code in alternativen)
        {
            var ra = await AufgabenPruefer.PruefenAsync(a, code);
            Assert.True(ra.Bestanden, $"{id}: Alternative wird abgelehnt – {ra.Titel} {ra.Details}\n{code}");
        }
        foreach (var code in falsche)
            Assert.False((await AufgabenPruefer.PruefenAsync(a, code)).Bestanden, $"{id}: falsche Lösung wird akzeptiert\n{code}");
    }

    static FreieStufe TestStufe(int n) => new() { Id = "t", Titel = "Test", Aufgaben = Enumerable.Range(1, n).Select(i => new Aufgabe { Id = "a" + i }).ToList() };

    [Fact]
    public void Start_ist_erste_offene_Aufgabe()
    {
        var s = TestStufe(4);
        Assert.Equal("a1", FreieAufgabenStatus.Start(s, new HashSet<string>())!.Id);
        Assert.Equal("a3", FreieAufgabenStatus.Start(s, new HashSet<string> { "a1", "a2" })!.Id);
        Assert.Equal("a1", FreieAufgabenStatus.Start(s, new HashSet<string> { "a1", "a2", "a3", "a4" })!.Id);
        Assert.Null(FreieAufgabenStatus.Start(TestStufe(0), new HashSet<string>()));
    }

    [Fact]
    public void Ueberspringen_fuehrt_zur_naechsten_offenen_Aufgabe()
    {
        var s = TestStufe(5);
        var erledigt = new HashSet<string> { "a2", "a3" };
        Assert.Equal("a4", FreieAufgabenStatus.Naechste(s, s.Aufgaben[0], erledigt)!.Id);   // erledigte werden übersprungen
        Assert.Equal("a1", FreieAufgabenStatus.Naechste(s, s.Aufgaben[4], erledigt)!.Id);   // am Ende geht es vorn weiter
        Assert.Equal("a5", FreieAufgabenStatus.Naechste(s, s.Aufgaben[3], erledigt)!.Id);
        // Alles erledigt: einfach der Reihe nach weiter
        var alle = s.Aufgaben.Select(a => a.Id).ToHashSet();
        Assert.Equal("a3", FreieAufgabenStatus.Naechste(s, s.Aufgaben[1], alle)!.Id);
        Assert.Equal("a1", FreieAufgabenStatus.Naechste(s, s.Aufgaben[4], alle)!.Id);
        Assert.Null(FreieAufgabenStatus.Naechste(TestStufe(1), TestStufe(1).Aufgaben[0], erledigt));
    }

    [Fact]
    public void Erledigt_zaehlt_nur_Aufgaben_der_Stufe()
    {
        var s = TestStufe(3);
        var erledigt = new HashSet<string> { "a1", "a3", "fremd" };
        Assert.Equal(2, FreieAufgabenStatus.Erledigt(s, erledigt));
        Assert.False(FreieAufgabenStatus.AlleErledigt(s, erledigt));
        erledigt.Add("a2");
        Assert.True(FreieAufgabenStatus.AlleErledigt(s, erledigt));
    }

    [Fact]
    public void Erledigte_freie_Aufgaben_werden_gespeichert_und_geladen()
    {
        var f = new Fortschritt();
        f.ErledigteFreieAufgaben.Add("fl01");
        f.ErledigteFreieAufgaben.Add("fs12");
        f.LetzteFreieAufgabe = "fs12";
        var geladen = Fortschritt.AusJson(f.LernstandJson());
        Assert.Equal(new[] { "fl01", "fs12" }, geladen.ErledigteFreieAufgaben.OrderBy(x => x));
        Assert.Equal("fs12", geladen.LetzteFreieAufgabe);
        // Freie Aufgaben zählen nicht als gelöste Lektionsaufgaben (Fortschritt und Erfolge der Lektionen bleiben unverändert).
        Assert.Empty(geladen.GeloesteAufgaben);
    }

    [Fact]
    public void Alter_Lernstand_ohne_freie_Aufgaben_laedt()
    {
        var f = Fortschritt.AusJson("{\"GeloesteAufgaben\":[\"l01a1\"]}");
        Assert.NotNull(f.ErledigteFreieAufgaben);
        Assert.Empty(f.ErledigteFreieAufgaben);
        var g = Fortschritt.AusJson("{\"ErledigteFreieAufgaben\":null,\"LetzteFreieAufgabe\":\"  \"}");
        Assert.NotNull(g.ErledigteFreieAufgaben);
        Assert.Null(g.LetzteFreieAufgabe);
    }
}
