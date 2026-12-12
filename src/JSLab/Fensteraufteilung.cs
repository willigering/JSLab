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
        leiste.Children.Add(Knopf("Standard", "Ursprüngliche Aufteilung wiederherstellen (Strg+0)", Zuruecksetzen));
        t.Wurzel.Children.Add(leiste);
        var m = t.Haupt.Margin;
        t.Haupt.Margin = new Thickness(m.Left, 34, m.Right, m.Bottom);

        navTeiler = SpaltenTeiler(0, "Breite des Menüs ändern");
        listeTeiler = SpaltenTeiler(1, "Breite der Kursliste ändern");
        navGriff = Griff(t.Haupt, 18, 48, null);
        listeGriff = Griff(t.Haupt, 18, 48, null);
        aufgabeGriff = Griff(t.Haupt, 18, 48, null);
        ausgabeGriff = Griff(t.ArbeitRaster, 48, 18, null);
        editorGriff = Griff(t.ArbeitRaster, 48, 18, null);
        editorGriff.Click += (_, _) => Umschalten(Layoutregeln.Editor);
        navGriff.Click += (_, _) => NavKlappen();
        listeGriff.Click += (_, _) => Umschalten(Layoutregeln.Liste);
        aufgabeGriff.Click += (_, _) => AufgabeKlappen();
        ausgabeGriff.Click += (_, _) => Umschalten(Layoutregeln.Ausgabe);
        t.ArbeitTeiler.DragCompleted += (_, _) => Merken();
        t.AusgabeTeiler.DragCompleted += (_, _) => Merken();

        t.Fenster.PreviewKeyDown += Tasten;
        t.Wurzel.SizeChanged += (_, _) => Anwenden();
        t.Fenster.Loaded += (_, _) => Anwenden();
        t.Fenster.Closing += (_, _) => Layoutregeln.Speichern(z, t.Datei);
        Anwenden();
    }

    // ===================================================== Dreiecke zum Ein- und Ausklappen

    Button navGriff, listeGriff, aufgabeGriff, ausgabeGriff, editorGriff;

    static System.Windows.Media.Brush Pinsel(string schluessel, System.Windows.Media.Brush ersatz) =>
        Application.Current.TryFindResource(schluessel) as System.Windows.Media.Brush ?? ersatz;

    /// <summary>Kleiner, gut sichtbarer Anfasser mit Dreieck, mittig an der Kante eines Bereichs.</summary>
    static Button Griff(Panel eltern, double breite, double hoehe, string tipp)
    {
        var vorlage = (ControlTemplate)System.Windows.Markup.XamlReader.Parse(
            "<ControlTemplate xmlns='http://schemas.microsoft.com/winfx/2006/xaml/presentation' xmlns:x='http://schemas.microsoft.com/winfx/2006/xaml' TargetType='Button'>" +
            "<Border x:Name='R' Background='{TemplateBinding Background}' BorderBrush='{TemplateBinding BorderBrush}' BorderThickness='{TemplateBinding BorderThickness}' CornerRadius='3' Opacity='0.9'>" +
            "<ContentPresenter HorizontalAlignment='Center' VerticalAlignment='Center'/></Border>" +
            "<ControlTemplate.Triggers><Trigger Property='IsMouseOver' Value='True'><Setter TargetName='R' Property='Opacity' Value='1'/><Setter TargetName='R' Property='BorderThickness' Value='2'/></Trigger></ControlTemplate.Triggers></ControlTemplate>");
        var b = new Button
        {
            Width = breite, Height = hoehe, Padding = new Thickness(0), Cursor = Cursors.Hand, Focusable = false, ToolTip = tipp,
            FontSize = 11, FontWeight = FontWeights.Bold, BorderThickness = new Thickness(1), Template = vorlage,
            Background = Pinsel("Panel", System.Windows.Media.Brushes.Black),
            Foreground = Pinsel("Akzent", System.Windows.Media.Brushes.Orange),
            BorderBrush = Pinsel("Akzent", System.Windows.Media.Brushes.Orange),
            Visibility = Visibility.Collapsed,
        };
        Panel.SetZIndex(b, 40);
        eltern.Children.Add(b);
        return b;
    }

    /// <summary>Setzt einen Griff vollständig in seine Spalte (kein Überstand, damit nichts abgeschnitten wird oder andere Griffe überdeckt). Jeder Griff hat eine eigene Höhe: Menü oben, Liste Mitte, Aufgabe unten.</summary>
    static void Setze(Button b, string pfeil, string tipp, int spalte, HorizontalAlignment h, double versatz)
    {
        b.Content = pfeil; b.ToolTip = tipp;
        Grid.SetColumn(b, spalte); Grid.SetRowSpan(b, 99);
        b.HorizontalAlignment = h; b.VerticalAlignment = VerticalAlignment.Center;
        b.Margin = new Thickness(0, versatz * 2, 0, 0);
        b.Visibility = Visibility.Visible;
    }

    const double SlotNav = -56, SlotListe = 0, SlotAufgabe = 56;

    void GriffeAnwenden(Seitenart art)
    {
        bool lernpfad = art == Seitenart.Lernpfad;
        bool nav = sichtbar.Contains(Layoutregeln.Nav), liste = sichtbar.Contains(Layoutregeln.Liste);
        bool lektion = sichtbar.Contains(Layoutregeln.Lektion);
        bool editor = sichtbar.Contains(Layoutregeln.Editor), ausgabe = sichtbar.Contains(Layoutregeln.Ausgabe);
        bool arbeit = editor || ausgabe;

        // Menü: zwischen Beschriftung und schmaler Symbolleiste
        navGriff.Visibility = Visibility.Collapsed;
        if (nav && art != Seitenart.NurEditor)
            Setze(navGriff, navKompakt ? "▶" : "◀", navKompakt ? "Menü ausklappen (Beschriftungen anzeigen)" : "Menü einklappen (nur Symbole)", 0, HorizontalAlignment.Right, SlotNav);

        // Kursliste
        listeGriff.Visibility = Visibility.Collapsed;
        if (lernpfad && !z.Fokus)
        {
            if (liste) Setze(listeGriff, "◀", "Kursliste einklappen", 1, HorizontalAlignment.Right, SlotListe);
            else Setze(listeGriff, "▶", "Kursliste öffnen", lektion ? 2 : 4, HorizontalAlignment.Left, SlotListe);
        }

        // Aufgabe
        aufgabeGriff.Visibility = Visibility.Collapsed;
        if (lernpfad)
        {
            if (lektion && arbeit) Setze(aufgabeGriff, "◀", "Aufgabe einklappen", 4, HorizontalAlignment.Left, SlotAufgabe);
            else if (!lektion && arbeit) Setze(aufgabeGriff, "▶", "Aufgabe öffnen", 4, HorizontalAlignment.Left, SlotAufgabe);
            else if (lektion && !arbeit) Setze(aufgabeGriff, "▶", "Editor öffnen", 2, HorizontalAlignment.Right, SlotAufgabe);
        }

        // Editor oben, Ausgabe unten: ein Dreieck je Bereich, mittig an der Trennkante
        ausgabeGriff.Visibility = Visibility.Collapsed;
        editorGriff.Visibility = Visibility.Collapsed;
        if (editor && ausgabe)
        {
            Kante(editorGriff, "▲", "Editor einklappen", 1, VerticalAlignment.Bottom, -28);
            Kante(ausgabeGriff, "▼", "Ausgabe einklappen", 3, VerticalAlignment.Top, 28);
        }
        else if (editor)
            Kante(ausgabeGriff, "▲", "Ausgabe öffnen", 1, VerticalAlignment.Bottom, 0);
        else if (ausgabe)
            Kante(editorGriff, "▼", "Editor öffnen", 3, VerticalAlignment.Top, 0);
    }

    static void Kante(Button b, string pfeil, string tipp, int zeile, VerticalAlignment v, double seitlich)
    {
        b.Content = pfeil; b.ToolTip = tipp;
        Grid.SetRow(b, zeile);
        b.HorizontalAlignment = HorizontalAlignment.Center; b.VerticalAlignment = v;
        b.Margin = new Thickness(seitlich, 0, -seitlich, 0);
        b.Visibility = Visibility.Visible;
    }

    void NavKlappen()
    {
        z.NavBreite = navKompakt ? Layoutregeln.NavStandard : Layoutregeln.NavMin;
        z = Layoutregeln.Bereinigen(z);
        Anwenden();
        Layoutregeln.Speichern(z, t.Datei);
    }

    void AufgabeKlappen()
    {
        bool lektion = sichtbar.Contains(Layoutregeln.Lektion);
        bool arbeit = sichtbar.Contains(Layoutregeln.Editor) || sichtbar.Contains(Layoutregeln.Ausgabe);
        if (lektion && !arbeit) Umschalten(Layoutregeln.Editor);
        else Umschalten(Layoutregeln.Lektion);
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
        GriffeAnwenden(art);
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

    void Zuruecksetzen()
    {
        z = Layoutzustand.Standard();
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
