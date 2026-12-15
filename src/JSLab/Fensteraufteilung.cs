#nullable disable
using System.IO;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Controls.Primitives;
using System.Windows.Input;
using JSLab.Engine;

namespace JSLab;

/// <summary>
/// Ein- und ausklappbare Bereiche, Fokusansicht, verschiebbare Teiler und gemerkte Aufteilung.
/// Die Leiste oben rechts bleibt immer sichtbar, damit sich jeder Bereich wieder öffnen lässt.
/// </summary>
public sealed class Fensteraufteilung
{
    public sealed class Teile
    {
        public Window Fenster;
        public Grid Haupt;           // Spalten: Navigation, Liste, Aufgabe, Teiler, Arbeitsbereich
        public FrameworkElement Nav, Liste, Lektion, Seiten, Arbeit;
        public GridSplitter ArbeitTeiler;
        public Grid ArbeitRaster;    // Zeilen: Kopf, Editor, Teiler, Unten
        public FrameworkElement EditorFlaeche;
        public GridSplitter AusgabeTeiler;
        public Grid UntenRaster;     // Zeilen: Ausführen-Leiste, Ausgabe
        public FrameworkElement AusgabeFlaeche;
        public Panel Wurzel;
        public string Datei;
        /// <summary>Öffnet oder schließt die Code-Notizen (Knopf „Notizen“ in der Leiste).</summary>
        public Action NotizenUmschalten;
    }

    static readonly (string Id, string Text, Key Taste)[] Schalter =
    {
        (Layoutregeln.Nav, "Menü", Key.D1), (Layoutregeln.Liste, "Liste", Key.D2), (Layoutregeln.Lektion, "Aufgabe", Key.D3),
        (Layoutregeln.Editor, "Editor", Key.D4), (Layoutregeln.Ausgabe, "Ausgabe", Key.D5),
    };

    readonly Teile t;
    readonly Dictionary<string, Button> knoepfe = new();
    readonly Button fokusKnopf;
    Layoutzustand z;
    HashSet<string> sichtbar = new(Layoutregeln.Bereiche);
    string zuletzt;
    GridSplitter navTeiler, listeTeiler;
    bool listeTemporaer, navKompakt;
    /// <summary>Wird ausgelöst, wenn das Menü zur schmalen Symbolleiste wird oder wieder Beschriftungen zeigt.</summary>
    public event Action<bool> NavKompaktGeaendert;
    public bool NavKompakt => navKompakt;

    public Fensteraufteilung(Teile teile)
    {
        t = teile;
        z = Layoutregeln.Laden(t.Datei);

        t.Fenster.MinWidth = Math.Min(t.Fenster.MinWidth, SystemParameters.WorkArea.Width);
        t.Fenster.MinHeight = Math.Min(t.Fenster.MinHeight, SystemParameters.WorkArea.Height);
        t.Fenster.Width = Math.Min(t.Fenster.Width, SystemParameters.WorkArea.Width);
        t.Fenster.Height = Math.Min(t.Fenster.Height, SystemParameters.WorkArea.Height);

        var leiste = new StackPanel { Orientation = Orientation.Horizontal, HorizontalAlignment = HorizontalAlignment.Right, VerticalAlignment = VerticalAlignment.Top, Margin = new Thickness(0, 5, 12, 0) };
        foreach (var (id, text, taste) in Schalter)
        {
            var k = Knopf(text, $"{text} ein- oder ausblenden (Strg+{taste - Key.D0})", () => Umschalten(id));
            knoepfe[id] = k;
            leiste.Children.Add(k);
        }
        if (t.NotizenUmschalten != null) leiste.Children.Add(Knopf("Notizen", "Code-Notizen öffnen oder schließen", t.NotizenUmschalten));
        fokusKnopf = Knopf("Fokus", "Menü und Kursliste ausblenden, noch einmal zum Zurückholen (F11)", FokusUmschalten);
        fokusKnopf.Margin = new Thickness(12, 0, 0, 0);
        leiste.Children.Add(fokusKnopf);
        var reset = Knopf("Zurücksetzen", "Fenster zurücksetzen: alle Bereiche einblenden, Breiten und Höhen auf Standard (Strg+0)", Zuruecksetzen);
        if (Application.Current.TryFindResource("Akzent") is System.Windows.Media.Brush akzent) { reset.Foreground = akzent; reset.BorderBrush = akzent; }
        reset.Margin = new Thickness(12, 0, 0, 0);
        reset.FontWeight = FontWeights.SemiBold;
        leiste.Children.Add(reset);
        t.Wurzel.Children.Add(leiste);
        var m = t.Haupt.Margin;
        t.Haupt.Margin = new Thickness(m.Left, 34, m.Right, m.Bottom);

        navTeiler = SpaltenTeiler(0, "Breite des Menüs ändern");
        listeTeiler = SpaltenTeiler(1, "Breite der Kursliste ändern");
        t.ArbeitTeiler.DragCompleted += (_, _) => Merken();
        t.AusgabeTeiler.DragCompleted += (_, _) => Merken();

        t.Fenster.PreviewKeyDown += Tasten;
        t.Wurzel.SizeChanged += (_, _) => Anwenden();
        t.Fenster.Loaded += (_, _) => Anwenden();
        t.Fenster.Closing += (_, _) => Layoutregeln.Speichern(z, t.Datei);
        Anwenden();
    }

    static Button Knopf(string text, string tipp, Action klick)
    {
        var k = new Button { Content = text, ToolTip = tipp, FontSize = 11, Padding = new Thickness(8, 2, 8, 2), Margin = new Thickness(2, 0, 0, 0), Focusable = true };
        if (Application.Current.TryFindResource("RandKnopf") is Style stil) k.Style = stil;
        k.Click += (_, _) => klick();
        return k;
    }

    GridSplitter SpaltenTeiler(int spalte, string tipp)
    {
        var teiler = new GridSplitter
        {
            Width = 8, HorizontalAlignment = HorizontalAlignment.Right, VerticalAlignment = VerticalAlignment.Stretch,
            Background = System.Windows.Media.Brushes.Transparent, ResizeBehavior = GridResizeBehavior.CurrentAndNext,
            Cursor = Cursors.SizeWE, ToolTip = tipp, KeyboardIncrement = 20,
        };
        Grid.SetColumn(teiler, spalte);
        Panel.SetZIndex(teiler, 5);
        teiler.DragCompleted += (_, _) => Merken();
        t.Haupt.Children.Add(teiler);
        return teiler;
    }

    Seitenart Art =>
        Grid.GetColumn(t.Arbeit) == 1 ? Seitenart.NurEditor
        : t.Seiten.Visibility == Visibility.Visible ? Seitenart.Seite
        : Seitenart.Lernpfad;

    double Breite => t.Wurzel.ActualWidth > 0 ? t.Wurzel.ActualWidth : t.Fenster.Width;

    /// <summary>Nach jedem Seitenwechsel und bei Größenänderungen aufrufen.</summary>
    public void Anwenden()
    {
        var art = Art;
        sichtbar = Layoutregeln.Sichtbar(z, Breite, art, zuletzt);
        var spalten = t.Haupt.ColumnDefinitions;
        var (nav, liste) = Layoutregeln.Seitenbreiten(z, sichtbar, Breite, art);
        bool arbeit = sichtbar.Contains(Layoutregeln.Editor) || sichtbar.Contains(Layoutregeln.Ausgabe);

        Spalte(spalten[0], new GridLength(nav), sichtbar.Contains(Layoutregeln.Nav) ? Layoutregeln.NavMin : 0);
        bool kompakt = sichtbar.Contains(Layoutregeln.Nav) && nav < Layoutregeln.NavKompaktBis;
        if (kompakt != navKompakt) { navKompakt = kompakt; NavKompaktGeaendert?.Invoke(kompakt); }
        t.Nav.Visibility = Sicht(sichtbar.Contains(Layoutregeln.Nav));

        if (art == Seitenart.Lernpfad)
        {
            bool l = sichtbar.Contains(Layoutregeln.Liste), a = sichtbar.Contains(Layoutregeln.Lektion);
            t.Liste.Visibility = Sicht(l);
            t.Lektion.Visibility = Sicht(a);
            Spalte(spalten[1], new GridLength(liste), l ? Layoutregeln.ListeMin : 0);
            double anteil = a && arbeit ? z.LektionAnteil : 1;
            Spalte(spalten[2], a ? new GridLength(anteil, GridUnitType.Star) : new GridLength(0), a ? Layoutregeln.LektionMin : 0);
            Spalte(spalten[4], arbeit ? new GridLength(a ? 1 - z.LektionAnteil : 1, GridUnitType.Star) : new GridLength(0), arbeit ? Layoutregeln.ArbeitMin : 0);
            t.ArbeitTeiler.Visibility = Sicht(a && arbeit);
            Spalte(spalten[3], new GridLength(a && arbeit ? 10 : 0), 0);
        }
        else
        {
            Spalte(spalten[1], new GridLength(liste), 0);
            Spalte(spalten[2], new GridLength(z.LektionAnteil, GridUnitType.Star), art == Seitenart.Seite ? 200 : 0);
            Spalte(spalten[4], arbeit ? new GridLength(1 - z.LektionAnteil, GridUnitType.Star) : new GridLength(0), arbeit ? Layoutregeln.ArbeitMin : 0);
            Spalte(spalten[3], new GridLength(arbeit ? 10 : 0), 0);
        }
        t.Arbeit.Visibility = Sicht(arbeit);
        navTeiler.Visibility = Sicht(sichtbar.Contains(Layoutregeln.Nav) && art != Seitenart.NurEditor);
        listeTeiler.Visibility = Sicht(art == Seitenart.Lernpfad && sichtbar.Contains(Layoutregeln.Liste));

        var zeilen = t.ArbeitRaster.RowDefinitions;
        bool editor = sichtbar.Contains(Layoutregeln.Editor), ausgabe = sichtbar.Contains(Layoutregeln.Ausgabe);
        t.EditorFlaeche.Visibility = Sicht(editor);
        t.AusgabeFlaeche.Visibility = Sicht(ausgabe);
        t.AusgabeTeiler.Visibility = Sicht(editor && ausgabe);
        Zeile(zeilen[1], editor ? new GridLength(1, GridUnitType.Star) : new GridLength(0), editor ? Layoutregeln.EditorMin : 0);
        Zeile(zeilen[3],
            !ausgabe ? GridLength.Auto : editor ? new GridLength(Layoutregeln.Ausgabehoehe(z, t.ArbeitRaster.ActualHeight)) : new GridLength(1, GridUnitType.Star),
            ausgabe ? Layoutregeln.AusgabeMin : 0);
        t.UntenRaster.RowDefinitions[1].Height = ausgabe ? new GridLength(1, GridUnitType.Star) : new GridLength(0);

        foreach (var (id, knopf) in knoepfe)
        {
            bool passt = art == Seitenart.Lernpfad || id != Layoutregeln.Liste && id != Layoutregeln.Lektion;
            knopf.IsEnabled = passt;
            knopf.Opacity = sichtbar.Contains(id) ? 1 : 0.5;
        }
        fokusKnopf.Opacity = z.Fokus ? 1 : 0.7;
        fokusKnopf.Content = z.Fokus ? "Fokus beenden" : "Fokus";
    }

    static Visibility Sicht(bool ja) => ja ? Visibility.Visible : Visibility.Collapsed;
    static void Spalte(ColumnDefinition s, GridLength breite, double min) { s.MinWidth = min; s.Width = breite; }
    static void Zeile(RowDefinition r, GridLength hoehe, double min) { r.MinHeight = min; r.Height = hoehe; }

    public void Umschalten(string id)
    {
        if (sichtbar.Contains(id))
        {
            if (!z.Verborgen.Contains(id)) z.Verborgen.Add(id);
            if (zuletzt == id) zuletzt = null;
        }
        else
        {
            z.Verborgen.Remove(id);
            if (id is Layoutregeln.Nav or Layoutregeln.Liste) z.Fokus = false;
            zuletzt = id;
        }
        Anwenden();
        Layoutregeln.Speichern(z, t.Datei);
    }

    /// <summary>Beim Ausführen, Prüfen oder wenn eine Eingabe erwartet wird.</summary>
    public void ZeigeAusgabe()
    {
        if (!sichtbar.Contains(Layoutregeln.Ausgabe)) Umschalten(Layoutregeln.Ausgabe);
    }

    void FokusUmschalten()
    {
        z.Fokus = !z.Fokus;
        zuletzt = null;
        Anwenden();
        Layoutregeln.Speichern(z, t.Datei);
    }

    /// <summary>Knopf „Lektionen“ in der Aufgabe: Liste kurz öffnen, nach der Auswahl schließt sie wieder.</summary>
    public void ListeUmschaltenKurz()
    {
        if (Art != Seitenart.Lernpfad) return;
        bool offen = sichtbar.Contains(Layoutregeln.Liste);
        listeTemporaer = !offen;
        Umschalten(Layoutregeln.Liste);
    }

    public void ListeSchliessenWennKurz()
    {
        if (!listeTemporaer) return;
        listeTemporaer = false;
        if (sichtbar.Contains(Layoutregeln.Liste)) Umschalten(Layoutregeln.Liste);
    }

    /// <summary>Fenster zurücksetzen: alle Bereiche sichtbar (auch die Kursliste), Standardbreiten und -höhen, Fokus aus; wird gespeichert.</summary>
    void Zuruecksetzen()
    {
        z = Layoutzustand.Standard();
        z.Verborgen.Clear();
        z.Fokus = false;
        listeTemporaer = false;
        zuletzt = null;
        Anwenden();
        Layoutregeln.Speichern(z, t.Datei);
    }

    /// <summary>Nach dem Ziehen eines Teilers die neuen Maße übernehmen.</summary>
    void Merken()
    {
        var spalten = t.Haupt.ColumnDefinitions;
        if (sichtbar.Contains(Layoutregeln.Nav)) z.NavBreite = spalten[0].ActualWidth;
        if (sichtbar.Contains(Layoutregeln.Liste)) z.ListeBreite = spalten[1].ActualWidth;
        double aufgabe = spalten[2].ActualWidth, arbeit = spalten[4].ActualWidth;
        if (Art == Seitenart.Lernpfad && aufgabe > 0 && arbeit > 0) z.LektionAnteil = aufgabe / (aufgabe + arbeit);
        if (sichtbar.Contains(Layoutregeln.Ausgabe) && sichtbar.Contains(Layoutregeln.Editor))
            z.AusgabeHoehe = t.ArbeitRaster.RowDefinitions[3].ActualHeight;
        z = Layoutregeln.Bereinigen(z);
        Anwenden();
        Layoutregeln.Speichern(z, t.Datei);
    }

    void Tasten(object sender, KeyEventArgs e)
    {
        if (e.Key == Key.F11 || e.Key == Key.System && e.SystemKey == Key.F11) { FokusUmschalten(); e.Handled = true; return; }
        if (Keyboard.Modifiers != ModifierKeys.Control) return;
        if (e.Key is Key.D0 or Key.NumPad0) { Zuruecksetzen(); e.Handled = true; return; }
        foreach (var (id, _, taste) in Schalter)
            if (e.Key == taste || e.Key == Key.NumPad0 + (taste - Key.D0))
            {
                if (knoepfe[id].IsEnabled) Umschalten(id);
                e.Handled = true;
            }
    }
}
