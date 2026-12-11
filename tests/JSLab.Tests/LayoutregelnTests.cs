using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

public class LayoutregelnTests
{
    static HashSet<string> Sicht(double breite, Layoutzustand? z = null, Seitenart art = Seitenart.Lernpfad, string? zuletzt = null) =>
        Layoutregeln.Sichtbar(z ?? new Layoutzustand(), breite, art, zuletzt);

    [Theory]
    [InlineData(1920)]
    [InlineData(1366)]
    [InlineData(1280)]
    public void Gaengige_Aufloesungen_zeigen_alle_Bereiche(double breite) => Assert.Equal(5, Sicht(breite).Count);

    [Theory]
    [InlineData(1024)] // 1280 bei 125 %
    [InlineData(911)]  // 1366 bei 150 %
    [InlineData(853)]  // 1280 bei 150 %
    public void Bei_Skalierung_passt_alles_ohne_Abschneiden(double breite)
    {
        var z = new Layoutzustand();
        var s = Sicht(breite, z);
        Assert.True(Layoutregeln.Mindestbreite(s, Seitenart.Lernpfad) <= breite);
        Assert.Contains(Layoutregeln.Editor, s);
        Assert.Empty(z.Verborgen); // automatisches Ausblenden ändert die gespeicherte Wahl nicht
        var (nav, liste) = Layoutregeln.Seitenbreiten(z, s, breite, Seitenart.Lernpfad);
        double belegt = nav + liste + Layoutregeln.Rand + Layoutregeln.LektionMin + Layoutregeln.ArbeitMin;
        Assert.True(belegt <= breite + 0.001);
    }

    [Fact]
    public void Ausdruecklich_geoeffneter_Bereich_bleibt_auch_wenn_es_eng_ist()
    {
        var s = Sicht(880, zuletzt: Layoutregeln.Liste);
        Assert.Contains(Layoutregeln.Liste, s);
        Assert.DoesNotContain(Layoutregeln.Nav, s);
    }

    [Fact]
    public void Fokus_blendet_Menue_und_Liste_aus()
    {
        var s = Sicht(1920, new Layoutzustand { Fokus = true });
        Assert.Equal(new[] { "ausgabe", "editor", "lektion" }, s.OrderBy(x => x));
    }

    [Fact]
    public void Es_bleibt_immer_ein_Arbeitsbereich()
    {
        var z = new Layoutzustand { Verborgen = { "lektion", "editor", "ausgabe" } };
        Assert.Contains(Layoutregeln.Editor, Sicht(1920, z));
        Assert.Contains(Layoutregeln.Editor, Sicht(1920, z, Seitenart.NurEditor));
    }

    [Fact]
    public void Speichern_Laden_und_kaputte_Werte()
    {
        string ordner = Path.Combine(Path.GetTempPath(), "layout-" + Guid.NewGuid().ToString("N"));
        string datei = Path.Combine(ordner, "layout.json");
        try
        {
            Layoutregeln.Speichern(new Layoutzustand { NavBreite = 200, AusgabeHoehe = 250, Verborgen = { "liste" }, Fokus = true }, datei);
            var z = Layoutregeln.Laden(datei);
            Assert.Equal((200d, 250d, true), (z.NavBreite, z.AusgabeHoehe, z.Fokus));
            Assert.Equal(new[] { "liste" }, z.Verborgen);

            File.WriteAllText(datei, "{\"Version\":3,\"NavBreite\":-5,\"ListeBreite\":99999,\"Verborgen\":[\"gibtsnicht\"]}");
            z = Layoutregeln.Laden(datei);
            Assert.Equal(Layoutregeln.NavStandard, z.NavBreite);
            Assert.Equal(Layoutregeln.ListeMax, z.ListeBreite);
            Assert.Empty(z.Verborgen);

            File.WriteAllText(datei, "{\"NavBreite\":300,\"Verborgen\":[]}"); // alte Aufteilung ohne Version
            z = Layoutregeln.Laden(datei);
            Assert.Equal(new[] { "liste" }, z.Verborgen);
            Assert.Equal(Layoutregeln.NavStandard, z.NavBreite);

            File.WriteAllText(datei, "kein json");
            Assert.Equal(Layoutregeln.NavStandard, Layoutregeln.Laden(datei).NavBreite);
        }
        finally { Directory.Delete(ordner, true); }
    }
}
