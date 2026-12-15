using System.Windows;
using System.Windows.Controls;
using System.Windows.Threading;

namespace JSLab;

public partial class MainWindow
{
    // Editor-Text beim Start der letzten Prüfung. Wer danach weitertippt, behält den Fokus im Editor.
    string pruefStartCode;

    /// <summary>
    /// Nach bestandener Prüfung bekommt der erste Knopf des Ergebnis-Kastens (meist „Nächste Aufgabe“) den Fokus: Enter springt weiter.
    /// Wer in den Editor klickt, schreibt dort ganz normal; Enter im Editor fügt weiter eine Zeile ein.
    /// </summary>
    void FokusAufWeiterKnopf(DependencyObject leiste, bool bestanden)
    {
        if (!bestanden) return;
        var knopf = ErsterKnopf(leiste);
        if (knopf == null || !knopf.IsEnabled) return;
        string name = ErsterText(knopf);
        knopf.ToolTip = string.IsNullOrEmpty(name) ? "Enter" : name + " (Enter)";
        string stand = pruefStartCode;
        Dispatcher.BeginInvoke(() =>
        {
            // Seit dem Prüfen im Editor weitergetippt: nichts verschieben.
            if (stand != null && Editor.Text != stand) return;
            if (DialogService.IstOffen) return;
            if (knopf.IsVisible && knopf.IsEnabled) knopf.Focus();
        }, DispatcherPriority.ApplicationIdle);
    }

    static Button ErsterKnopf(DependencyObject wurzel)
    {
        if (wurzel is Button b) return b;
        foreach (var kind in LogicalTreeHelper.GetChildren(wurzel))
            if (kind is DependencyObject d && ErsterKnopf(d) is { } treffer)
                return treffer;
        return null;
    }

    static string ErsterText(DependencyObject wurzel)
    {
        if (wurzel is TextBlock t && !string.IsNullOrWhiteSpace(t.Text) && t.FontFamily?.Source?.Contains("Icons") != true && t.Text.Length > 1) return t.Text;
        foreach (var kind in LogicalTreeHelper.GetChildren(wurzel))
            if (kind is DependencyObject d && ErsterText(d) is { Length: > 0 } text)
                return text;
        return null;
    }
}
