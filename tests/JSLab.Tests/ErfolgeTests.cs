using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

/// <summary>
/// Erfolge dürfen nur bei echten Leistungen greifen. Bedingungen, die bei leerem Kurs,
/// fehlenden Stufen oder 0 Aufgaben wahr wären (etwa Enumerable.All auf einer leeren Folge),
/// sind Fehler. Schwellen bleiben gültig, wenn der Kurs auf 27 Lektionen wächst.
/// Erfolge werden nicht gespeichert, sondern bei jedem Aufruf neu berechnet.
/// </summary>
public class ErfolgeTests
{
    static Aufgabe A(string id) => new() { Id = id, Titel = id };

    static Lektion L(string id, int stufe, int aufgaben, int quiz = 0)
    {
        var l = new Lektion { Id = id, Stufe = stufe, Titel = id };
        for (int i = 1; i <= aufgaben; i++)
            l.Aufgaben.Add(A($"{id}a{i}"));
        for (int i = 0; i < quiz; i++)
            l.Quiz.Add(new Quizfrage { Frage = $"q{i}", Antworten = ["a", "b"], Richtig = 0 });
        return l;
    }

    static Kurs KursMit(params Lektion[] lektionen) => new() { Lektionen = lektionen.ToList() };

    static Fortschritt Stand(Action<Fortschritt>? einrichten = null)
    {
        var f = new Fortschritt();
        einrichten?.Invoke(f);
        f.Bereinigen();
        return f;
    }

    static HashSet<string> Erreicht(Fortschritt f, Kurs k) => Erfolge.Erreicht(f, k);

    /// <summary>Der Stand von 0.1.0: eine Lektion in Stufe 1, Stufen 2–5 noch leer.</summary>
    static Kurs KursMitNurLektion1() => KursMit(L("l01", 1, 8, quiz: 1));

    [Fact]
    public void Leerer_Fortschritt_schaltet_nichts_frei_auch_wenn_nur_eine_Lektion_existiert()
    {
        var erreicht = Erreicht(Stand(), KursMitNurLektion1());
        Assert.Empty(erreicht);
    }

    [Fact]
    public void Fehlende_Stufen_sind_nicht_automatisch_fertig()
    {
        var erreicht = Erreicht(Stand(), KursMitNurLektion1());
        Assert.DoesNotContain("stufe1", erreicht);
        Assert.DoesNotContain("stufe2", erreicht);
        Assert.DoesNotContain("stufe3", erreicht);
        Assert.DoesNotContain("stufe4", erreicht);
        Assert.DoesNotContain("stufe5", erreicht);
        Assert.DoesNotContain("halb", erreicht);
        Assert.DoesNotContain("alles", erreicht);
    }

    [Fact]
    public void Komplett_leerer_Kurs_schaltet_keine_Kurs_Erfolge_frei()
    {
        var erreicht = Erreicht(Stand(), new Kurs());
        Assert.DoesNotContain("stufe1", erreicht);
        Assert.DoesNotContain("stufe2", erreicht);
        Assert.DoesNotContain("stufe3", erreicht);
        Assert.DoesNotContain("stufe4", erreicht);
        Assert.DoesNotContain("stufe5", erreicht);
        Assert.DoesNotContain("halb", erreicht);
        Assert.DoesNotContain("alles", erreicht);
        Assert.DoesNotContain("erste", erreicht);
        Assert.DoesNotContain("zehn", erreicht);
        Assert.DoesNotContain("quiz", erreicht);
        Assert.Empty(erreicht);
    }

    [Fact]
    public void Stufe_wird_erst_frei_wenn_ihre_Lektionen_wirklich_abgeschlossen_sind()
    {
        var kurs = KursMitNurLektion1();
        var vier = Stand(f => { foreach (var a in kurs.Lektionen[0].Aufgaben.Take(4)) f.GeloesteAufgaben.Add(a.Id); });
        Assert.DoesNotContain("stufe1", Erreicht(vier, kurs));
        Assert.DoesNotContain("erste", Erreicht(Stand(), kurs));

        var fuenf = Stand(f => { foreach (var a in kurs.Lektionen[0].Aufgaben.Take(5)) f.GeloesteAufgaben.Add(a.Id); });
        var mitFuenf = Erreicht(fuenf, kurs);
        Assert.Contains("erste", mitFuenf);
        Assert.Contains("stufe1", mitFuenf);
        Assert.Contains("halb", mitFuenf); // 5 von 8 ist mindestens die Hälfte
        Assert.DoesNotContain("stufe2", mitFuenf);
        Assert.DoesNotContain("alles", mitFuenf);
    }

    [Fact]
    public void Halb_und_alles_brauchen_mindestens_eine_Aufgabe_und_echte_Loesungen()
    {
        var kurs = KursMit(L("l01", 1, 8));
        Assert.DoesNotContain("halb", Erreicht(Stand(), kurs));
        var vier = Stand(f => { foreach (var a in kurs.Lektionen[0].Aufgaben.Take(4)) f.GeloesteAufgaben.Add(a.Id); });
        Assert.Contains("halb", Erreicht(vier, kurs));
        Assert.DoesNotContain("alles", Erreicht(vier, kurs));
        var alle = Stand(f => { foreach (var a in kurs.Lektionen[0].Aufgaben) f.GeloesteAufgaben.Add(a.Id); });
        Assert.Contains("halb", Erreicht(alle, kurs));
        Assert.Contains("alles", Erreicht(alle, kurs));
    }

    [Fact]
    public void Fremde_Aufgaben_Ids_zaehlen_nicht_als_eigene_Leistung()
    {
        var kurs = KursMitNurLektion1();
        var fremd = Stand(f =>
        {
            for (int i = 1; i <= 20; i++) f.GeloesteAufgaben.Add($"sl{i}");
            f.QuizPunkte["andere"] = 3;
        });
        var erreicht = Erreicht(fremd, kurs);
        Assert.DoesNotContain("erste", erreicht);
        Assert.DoesNotContain("zehn", erreicht);
        Assert.DoesNotContain("halb", erreicht);
        Assert.DoesNotContain("alles", erreicht);
        Assert.DoesNotContain("quiz", erreicht);
        Assert.Empty(erreicht);
    }

    [Fact]
    public void Schwellen_bleiben_beim_Wachstum_auf_27_Lektionen_gueltig()
    {
        var lektionen = new List<Lektion>();
        for (int i = 1; i <= 27; i++)
            lektionen.Add(L($"l{i:00}", stufe: (i - 1) / 6 + 1, aufgaben: 8, quiz: 1));
        var kurs = new Kurs { Lektionen = lektionen };
        Assert.Equal(27, kurs.Lektionen.Count);
        Assert.Equal(216, kurs.Lektionen.Sum(l => l.Aufgaben.Count));
        Assert.Equal(5, kurs.Lektionen.Select(l => l.Stufe).Distinct().Count());

        Assert.Empty(Erreicht(Stand(), kurs));

        var stufe1Fertig = Stand(f =>
        {
            foreach (var l in kurs.Lektionen.Where(l => l.Stufe == 1))
                foreach (var a in l.Aufgaben.Take(5))
                    f.GeloesteAufgaben.Add(a.Id);
        });
        var e1 = Erreicht(stufe1Fertig, kurs);
        Assert.Contains("stufe1", e1);
        Assert.Contains("erste", e1);
        Assert.Contains("zehn", e1);
        Assert.DoesNotContain("stufe2", e1);
        Assert.DoesNotContain("stufe5", e1);
        Assert.DoesNotContain("halb", e1);
        Assert.DoesNotContain("alles", e1);

        var halb = Stand(f =>
        {
            foreach (var a in kurs.Lektionen.SelectMany(l => l.Aufgaben).Take(108))
                f.GeloesteAufgaben.Add(a.Id);
        });
        var eh = Erreicht(halb, kurs);
        Assert.Contains("halb", eh);
        Assert.DoesNotContain("alles", eh);
        Assert.DoesNotContain("stufe5", eh);

        var alles = Stand(f =>
        {
            foreach (var a in kurs.Lektionen.SelectMany(l => l.Aufgaben))
                f.GeloesteAufgaben.Add(a.Id);
        });
        var ea = Erreicht(alles, kurs);
        Assert.Contains("alles", ea);
        Assert.Contains("halb", ea);
        Assert.Contains("stufe1", ea);
        Assert.Contains("stufe5", ea);
    }

    [Fact]
    public void Gespeicherter_leerer_Stand_wird_neu_bewertet_und_behaelt_keine_falschen_Erfolge()
    {
        // Erfolge stehen nicht in der Datei; ein 0.1.0-Stand ohne gelöste Aufgaben
        // darf nach dem Fehlerbeheben beim nächsten Start nichts mehr als frei zeigen.
        var json = """{"GeloesteAufgaben":[],"Ausfuehrungen":0,"ErfolgreicheLaeufe":0,"SpielwieseLaeufe":0}""";
        var f = Fortschritt.AusJson(json);
        Assert.Empty(Erreicht(f, KursMitNurLektion1()));
        Assert.Empty(Erreicht(f, new Kurs()));
    }

    [Fact]
    public void Echte_Leistungen_bleiben_nach_Neubewertung_erhalten()
    {
        var kurs = KursMitNurLektion1();
        var json = """{"GeloesteAufgaben":["l01a1","l01a2","l01a3","l01a4","l01a5"],"ErfolgreicheLaeufe":1}""";
        var erreicht = Erreicht(Fortschritt.AusJson(json), kurs);
        Assert.Contains("erste", erreicht);
        Assert.Contains("hallo", erreicht);
        Assert.Contains("stufe1", erreicht);
        Assert.Contains("halb", erreicht);
        Assert.DoesNotContain("stufe2", erreicht);
        Assert.DoesNotContain("alles", erreicht);
    }

    [Fact]
    public void Quiz_zahlt_nur_bei_vorhandenen_Fragen_und_voller_Punktzahl()
    {
        var kurs = KursMit(L("l01", 1, 8, quiz: 3), L("l02", 1, 8, quiz: 0));
        Assert.DoesNotContain("quiz", Erreicht(Stand(), kurs));
        var unvollstaendig = Stand(f => f.QuizPunkte["l01"] = 2);
        Assert.DoesNotContain("quiz", Erreicht(unvollstaendig, kurs));
        var voll = Stand(f => f.QuizPunkte["l01"] = 3);
        Assert.Contains("quiz", Erreicht(voll, kurs));
        Assert.DoesNotContain("quiz5", Erreicht(voll, kurs));
        var leerQuiz = Stand(f => f.QuizPunkte["l02"] = 0);
        Assert.DoesNotContain("quiz", Erreicht(leerQuiz, kurs));
    }
    /// <summary>Texte der Stufen-Erfolge müssen zu den fünf Stufen des eingebauten Kurses passen
    /// (nicht mehr z. B. „Stufe 3 (Methoden)“, wenn die Stufe „Daten &amp; Funktionen“ heißt).</summary>
    [Fact]
    public void Stufen_Erfolge_nennen_die_echten_Stufen_des_eingebauten_Kurses()
    {
        var kurs = KursLader.Laden();
        Assert.Equal(5, kurs.Stufen.Count);
        Assert.Equal(27, kurs.Lektionen.Count);
        var erwartet = new[] { "Grundlagen", "Kontrollstrukturen", "Daten & Funktionen", "Klassen & Objekte", "Projekte" };
        Assert.Equal(erwartet, kurs.Stufen.OrderBy(s => s.Nummer).Select(s => s.Titel).ToArray());
        foreach (var stufe in kurs.Stufen)
        {
            var erfolg = Erfolge.Alle.Single(e => e.Id == "stufe" + stufe.Nummer);
            string text = erfolg.Titel + " " + erfolg.Beschreibung;
            Assert.Contains(stufe.Titel, text);
            Assert.Contains($"Stufe {stufe.Nummer}", erfolg.Beschreibung);
        }
        string alle = string.Join(" | ", Erfolge.Alle.Select(e => e.Titel + " — " + e.Beschreibung));
        Assert.DoesNotContain("Methodiker", alle);
        Assert.DoesNotContain("(Methoden)", alle);
    }
}

