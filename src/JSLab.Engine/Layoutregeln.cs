using System.Text.Json;

namespace JSLab.Engine;

/// <summary>Was der Benutzer an der Fensteraufteilung eingestellt hat. Wird je App lokal gespeichert.</summary>
public sealed class Layoutzustand
{
    /// <summary>Stand der Standardaufteilung; ältere gespeicherte Aufteilungen werden einmal auf die neue Standardaufteilung gesetzt.</summary>
    public int Version { get; set; }
    public static Layoutzustand Standard() => new() { Version = Layoutregeln.AktuelleVersion, LektionAnteil = 0.38, Verborgen = { Layoutregeln.Liste } };

    public double NavBreite { get; set; } = Layoutregeln.NavStandard;
    public double ListeBreite { get; set; } = Layoutregeln.ListeStandard;
    /// <summary>Anteil der Aufgabenspalte an Aufgabe plus Editor.</summary>
    public double LektionAnteil { get; set; } = 0.5;
    public double AusgabeHoehe { get; set; } = Layoutregeln.AusgabeStandard;
    public List<string> Verborgen { get; set; } = new();
    public bool Fokus { get; set; }
}

public enum Seitenart { Lernpfad, Seite, NurEditor }

/// <summary>Reine Rechenregeln der Fensteraufteilung, ohne Oberfläche und deshalb testbar.</summary>
public static class Layoutregeln
{
    public const string Nav = "nav", Liste = "liste", Lektion = "lektion", Editor = "editor", Ausgabe = "ausgabe";
    public static readonly string[] Bereiche = { Nav, Liste, Lektion, Editor, Ausgabe };

    public const int AktuelleVersion = 3;
    /// <summary>Menü standardmäßig mit Beschriftung; per Dreieck auf die schmale Symbolleiste (NavMin) einklappbar, ab etwa 120 Breite zeigt es wieder Beschriftungen.</summary>
    public const double NavStandard = 210, NavMin = 72, NavMax = 360, NavKompaktBis = 120;
    public const double ListeStandard = 280, ListeMin = 200, ListeMax = 460;
    public const double LektionMin = 280, ArbeitMin = 340, SeiteMin = 420;
    public const double AusgabeStandard = 360, AusgabeMin = 190, EditorMin = 140;
    /// <summary>Ränder und Teiler, die immer Platz brauchen.</summary>
    public const double Rand = 34;

    public static Layoutzustand Laden(string datei)
    {
        try
        {
            if (File.Exists(datei))
            {
                var gelesen = JsonSerializer.Deserialize<Layoutzustand>(File.ReadAllText(datei));
                if (gelesen != null && gelesen.Version >= AktuelleVersion) return Bereinigen(gelesen);
            }
        }
        catch { /* beschädigte Datei: Standardaufteilung */ }
        return Layoutzustand.Standard();
    }

    public static void Speichern(Layoutzustand zustand, string datei)
    {
        try
        {
            zustand.Version = AktuelleVersion;
            Directory.CreateDirectory(Path.GetDirectoryName(datei)!);
            File.WriteAllText(datei, JsonSerializer.Serialize(zustand));
        }
        catch { /* Aufteilung ist Komfort, kein Grund für eine Fehlermeldung */ }
    }

    public static Layoutzustand Bereinigen(Layoutzustand? z)
    {
        z ??= new Layoutzustand();
        z.NavBreite = Grenzen(z.NavBreite, NavMin, NavMax, NavStandard);
        z.ListeBreite = Grenzen(z.ListeBreite, ListeMin, ListeMax, ListeStandard);
        z.LektionAnteil = Grenzen(z.LektionAnteil, 0.2, 0.8, 0.5);
        z.AusgabeHoehe = Grenzen(z.AusgabeHoehe, AusgabeMin, 2000, AusgabeStandard);
        z.Verborgen = (z.Verborgen ?? new()).Intersect(Bereiche).ToList();
        return z;
    }

    static double Grenzen(double wert, double min, double max, double standard) =>
        double.IsFinite(wert) && wert > 0 ? Math.Clamp(wert, min, max) : standard;

    /// <summary>
    /// Welche Bereiche bei dieser Fensterbreite zu sehen sind. Reicht der Platz nicht, weichen nacheinander
    /// Kursliste, Navigation und Aufgabe, ohne die gespeicherte Wahl zu ändern. Der zuletzt geöffnete Bereich bleibt.
    /// </summary>
    public static HashSet<string> Sichtbar(Layoutzustand z, double breite, Seitenart art, string? zuletztGeoeffnet = null)
    {
        var s = new HashSet<string>(Bereiche);
        s.ExceptWith(z.Verborgen);
        if (z.Fokus) { s.Remove(Nav); s.Remove(Liste); }
        if (art != Seitenart.Lernpfad) { s.Remove(Liste); s.Remove(Lektion); }
        // Es muss immer etwas zum Arbeiten da sein.
        if (!s.Contains(Editor) && !s.Contains(Ausgabe) && (art == Seitenart.NurEditor || !s.Contains(Lektion) && art == Seitenart.Lernpfad))
            s.Add(Editor);

        foreach (var kandidat in new[] { Liste, Nav, Lektion })
        {
            if (Mindestbreite(s, art) <= breite) break;
            if (kandidat == zuletztGeoeffnet) continue;
            if (kandidat == Lektion && !s.Contains(Editor) && !s.Contains(Ausgabe)) continue;
            s.Remove(kandidat);
        }
        return s;
    }

    public static double Mindestbreite(ICollection<string> s, Seitenart art)
    {
        double b = Rand;
        if (s.Contains(Nav)) b += NavMin;
        if (s.Contains(Liste)) b += ListeMin;
        if (s.Contains(Lektion)) b += LektionMin;
        if (art == Seitenart.Seite) b += SeiteMin;
        if (s.Contains(Editor) || s.Contains(Ausgabe)) b += ArbeitMin;
        return b;
    }

    /// <summary>Breiten für Navigation und Kursliste: gewünschte Werte, soweit der freie Platz reicht.</summary>
    public static (double Nav, double Liste) Seitenbreiten(Layoutzustand z, ICollection<string> s, double breite, Seitenart art)
    {
        double frei = Math.Max(0, breite - Mindestbreite(s, art));
        double nav = 0, liste = 0;
        if (s.Contains(Nav))
        {
            double mehr = Math.Min(frei, z.NavBreite - NavMin);
            nav = NavMin + mehr;
            frei -= mehr;
        }
        if (s.Contains(Liste))
            liste = ListeMin + Math.Min(frei, z.ListeBreite - ListeMin);
        // Auf Seiten ohne Kursliste behält die erste Seitenspalte ihre Breite.
        if (art == Seitenart.Seite) liste = Math.Min(z.ListeBreite, ListeMin + frei);
        return (nav, liste);
    }

    /// <summary>Höhe der Ausgabe: gewünschter Wert, aber der Editor behält seinen Platz.</summary>
    public static double Ausgabehoehe(Layoutzustand z, double arbeitsHoehe) =>
        arbeitsHoehe <= 0 ? z.AusgabeHoehe : Math.Max(AusgabeMin, Math.Min(z.AusgabeHoehe, arbeitsHoehe - 60 - EditorMin));
}
