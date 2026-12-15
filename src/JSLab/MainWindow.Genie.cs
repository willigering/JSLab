using System.Windows;
using System.Windows.Controls;
using JSLab.Engine;

namespace JSLab;

public partial class MainWindow
{
    /// <summary>Serie richtiger Prüfungen in Folge (pro Sitzung). Alle Auswertungen melden hier ihr Ergebnis.</summary>
    internal static readonly GenieSerie genie = new();

    /// <summary>Hervorgehobene Zeile im Ergebnis-Kasten, wenn die Serie "Du bist ein Genie!" auslöst.</summary>
    static Border GenieKasten() => new()
    {
        Background = Ui.Farbe("#2A2210"),
        BorderBrush = Ui.B("Gelb"),
        BorderThickness = new Thickness(3, 0, 0, 0),
        CornerRadius = new CornerRadius(0),
        Padding = new Thickness(12, 7, 12, 8),
        Margin = new Thickness(0, 0, 0, 10),
        Child = new TextBlock
        {
            Text = "✨ " + GenieSerie.Spruch + " ✨",
            FontSize = 17,
            FontWeight = FontWeights.Bold,
            Foreground = Ui.B("Gelb"),
            TextWrapping = TextWrapping.Wrap,
        },
    };
}
