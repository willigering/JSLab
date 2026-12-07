namespace JSLab.Engine;

/// <summary>
/// Regeln für „Lektion abgeschlossen“ und „Nächste Lektion“ (8 Aufgaben je Lektion).
/// Eine Lektion gilt ab <see cref="Schwelle"/> gelösten Aufgaben als abgeschlossen und schaltet die nächste frei;
/// „komplett“ ist sie erst, wenn alle Aufgaben gelöst sind.
/// (Die SharpLab-Sonderregel für alte Fortschrittsdateien mit 3–4 Aufgaben gibt es in JSLab nicht.)
/// </summary>
public static class Lektionsstatus
{
    public const int Schwelle = 5;

    public static int Geloest(Lektion l, ISet<string> geloest) => l.Aufgaben.Count(a => geloest.Contains(a.Id));

    /// <summary>Wie viele gelöste Aufgaben zum Abschließen nötig sind (bei Lektionen mit weniger Aufgaben: alle).</summary>
    public static int Noetig(Lektion l) => Math.Min(Schwelle, l.Aufgaben.Count);

    public static bool IstKomplett(Lektion l, ISet<string> geloest) => l.Aufgaben.Count > 0 && l.Aufgaben.All(a => geloest.Contains(a.Id));

    public static bool IstAbgeschlossen(Lektion l, ISet<string> geloest) =>
        l.Aufgaben.Count > 0 && Geloest(l, geloest) >= Noetig(l);

    /// <summary>„Nächste Lektion“ im Übungsbereich: unsichtbar, bis die Lektion abgeschlossen ist.</summary>
    public static bool NaechsteSichtbar(Lektion l, ISet<string> geloest) => l.Aufgaben.Count == 0 || IstAbgeschlossen(l, geloest);

    /// <summary>Grün hervorgehoben erst, wenn alle Aufgaben gelöst sind.</summary>
    public static bool NaechsteHervorgehoben(Lektion l, ISet<string> geloest) => l.Aufgaben.Count == 0 || IstKomplett(l, geloest);

    public static bool IstFreigeschaltet(IReadOnlyList<Lektion> lektionen, int index, ISet<string> geloest, bool allesFrei) =>
        allesFrei || index <= 0 || IstAbgeschlossen(lektionen[index - 1], geloest) || (index < lektionen.Count && Geloest(lektionen[index], geloest) > 0)
        // Wer schon weiter hinten gearbeitet hat, bekommt neu eingeschobene Lektionen nicht als Sperre vorgesetzt.
        || lektionen.Skip(index + 1).Any(l => Geloest(l, geloest) > 0);
}
