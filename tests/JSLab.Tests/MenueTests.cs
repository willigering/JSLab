using System.Text.RegularExpressions;
using Xunit;

namespace JSLab.Tests;

/// <summary>Reihenfolge des Seitenmenüs (Notizen, Begriffe, Erfolge und Design sind ausgeblendete Unterseiten der Menüpunkte Editor, Wissen, Fortschritt und Einstellungen); (Wunsch von Willi, Dez 2026): Lernen und Arbeiten oben, Feedback hervorgehoben
/// mit Abstand in der Mitte, Nachschlagen und Darstellung unten. Quelltext-Prüfung, weil WPF hier nicht startet.</summary>
public class MenueTests
{
    static string Xaml()
    {
        var d = new DirectoryInfo(AppContext.BaseDirectory);
        while (d != null && !File.Exists(Path.Combine(d.FullName, "JSLab.sln"))) d = d.Parent;
        Assert.NotNull(d);
        return File.ReadAllText(Path.Combine(d!.FullName, "src", "JSLab", "MainWindow.xaml"));
    }

    [Fact]
    public void Seitenmenue_hat_die_gewuenschte_Reihenfolge()
    {
        string xaml = Xaml();
        int start = xaml.IndexOf("x:Name=\"NavListe\"", StringComparison.Ordinal);
        int ende = xaml.IndexOf("</StackPanel>", start, StringComparison.Ordinal);
        Assert.True(start > 0 && ende > start);
        var eintraege = Regex.Matches(xaml[start..ende], "Content=\"([^\"]+)\"").Select(m => m.Groups[1].Value).ToArray();
        Assert.Equal(new[]
        {
            "Lernpfad", "Übungen", "Freie Aufgaben", "Code-Editor", "Code-Notizen", "Projekte", "Einstellungen",
            "Feedback",
            "Wissen", "Begriffe", "Fortschritt", "Erfolge", "Design",
        }, eintraege);
        // Feedback bleibt der hervorgehobene Aktionsknopf und hat oben und unten Abstand.
        var feedback = Regex.Match(xaml, "<Button x:Name=\"NavFeedback\"[^>]*>").Value;
        Assert.Contains("NavAktionKnopf", feedback);
        Assert.Matches("Margin=\"0,(1[2-9]|2\\d),0,(1[2-9]|2\\d)\"", feedback);
    }
}
