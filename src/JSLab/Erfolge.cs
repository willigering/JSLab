using JSLab.Engine;

namespace JSLab;

public sealed record Erfolg(string Id, string Titel, string Beschreibung, string Icon, Func<Fortschritt, Kurs, bool> Bedingung);

public static class Erfolge
{
    /// <summary>Eine Stufe zählt erst als fertig, wenn sie mindestens eine Lektion hat
    /// und jede dieser Lektionen abgeschlossen ist. Ohne Lektionen (z. B. solange der Kurs
    /// noch wächst) darf die Bedingung nicht greifen – <c>Enumerable.All</c> auf einer
    /// leeren Folge wäre sonst wahr.</summary>
    static bool StufeFertig(Fortschritt f, Kurs k, int stufe)
    {
        var lektionen = k.Lektionen.Where(l => l.Stufe == stufe);
        return lektionen.Any() && lektionen.All(l => Lektionsstatus.IstAbgeschlossen(l, f.GeloesteAufgaben));
    }

    static int AlleAufgaben(Kurs k) => k.Lektionen.Sum(l => l.Aufgaben.Count);

    /// <summary>Nur Aufgaben, die es im aktuellen Kurs wirklich gibt – fremde oder alte Ids zählen nicht.</summary>
    static int GeloesteImKurs(Fortschritt f, Kurs k) =>
        k.Lektionen.SelectMany(l => l.Aufgaben).Count(a => f.GeloesteAufgaben.Contains(a.Id));

    public static readonly IReadOnlyList<Erfolg> Alle = new List<Erfolg>
    {
        new("hallo", "Hallo, Welt!", "Dein erstes Programm erfolgreich ausgeführt.", "\uE768", (f, k) => f.ErfolgreicheLaeufe >= 1),
        new("erste", "Erste Übung", "Deine erste Aufgabe richtig gelöst.", "\uE73E", (f, k) => GeloesteImKurs(f, k) >= 1),
        new("fehlerjaeger", "Fehlerjäger", "Einen Syntaxfehler gefunden und behoben.", "\uEBE8", (f, k) => f.FehlerBehoben),
        new("endlos", "Endlos? Nicht mit mir!", "Eine Endlosschleife wurde gestoppt – passiert jedem mal.", "\uE895", (f, k) => f.EndlosschleifeGestoppt),
        new("quiz", "Quiz-Starter", "Ein Quiz komplett richtig beantwortet.", "\uE9CE", (f, k) => k.Lektionen.Any(l => l.Quiz.Count > 0 && f.QuizPunkte.GetValueOrDefault(l.Id) == l.Quiz.Count)),
        new("quiz5", "Quiz-Ass", "5 Quizze komplett richtig beantwortet.", "\uE9CE", (f, k) => k.Lektionen.Count(l => l.Quiz.Count > 0 && f.QuizPunkte.GetValueOrDefault(l.Id) == l.Quiz.Count) >= 5),
        new("zehn", "Fleißig", "10 Aufgaben gelöst.", "\uE8FB", (f, k) => GeloesteImKurs(f, k) >= 10),
        new("halb", "Halbzeit", "Die Hälfte aller Aufgaben gelöst.", "\uE9D2", (f, k) => { int n = AlleAufgaben(k); return n > 0 && GeloesteImKurs(f, k) * 2 >= n; }),
        new("spiel", "Spielkind", "5 Programme auf der Spielwiese ausgeführt.", "\uE7FC", (f, k) => f.SpielwieseLaeufe >= 5),
        new("hundert", "Dauerläufer", "100 Programme ausgeführt.", "\uE945", (f, k) => f.Ausfuehrungen >= 100),
        new("stufe1", "Grundlagen gemeistert", "Stufe 1 (Grundlagen) abgeschlossen.", "\uE8F1", (f, k) => StufeFertig(f, k, 1)),
        new("stufe2", "Herr der Schleifen", "Stufe 2 (Kontrollstrukturen) abgeschlossen.", "\uE8EE", (f, k) => StufeFertig(f, k, 2)),
        new("stufe3", "Datenmeister", "Stufe 3 (Daten & Funktionen) abgeschlossen.", "\uE943", (f, k) => StufeFertig(f, k, 3)),
        new("stufe4", "Objekt-Architekt", "Stufe 4 (Klassen & Objekte) abgeschlossen.", "\uE8B7", (f, k) => StufeFertig(f, k, 4)),
        new("stufe5", "Projekt-Profi", "Stufe 5 (Projekte) abgeschlossen.", "\uE7C1", (f, k) => StufeFertig(f, k, 5)),
        new("alles", "JavaScript-Profi", "Wirklich alle Aufgaben gelöst. Wahnsinn!", "\uE734", (f, k) => { int n = AlleAufgaben(k); return n > 0 && GeloesteImKurs(f, k) >= n; }),
    };

    /// <summary>Immer neu aus dem aktuellen Fortschritt berechnet, nie festgehalten.
    /// Fälschlich greifende Bedingungen fallen beim nächsten Start von selbst weg.</summary>
    public static HashSet<string> Erreicht(Fortschritt f, Kurs k) =>
        Alle.Where(e => e.Bedingung(f, k)).Select(e => e.Id).ToHashSet();
}
