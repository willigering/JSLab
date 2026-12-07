using System.Diagnostics;
using System.IO;
using System.Text;
using System.Windows;
using JSLab.Engine;

namespace JSLab;

public partial class MainWindow
{
    void TerminalAuswahl_Click(object sender, RoutedEventArgs e)
    {
        fortschritt.ExternesTerminal = TerminalAuswahl.IsChecked == true;
        fortschritt.Speichern();
    }

    /// <summary>Startet den Code mit dem mitgelieferten Node.js in einem eigenen Konsolenfenster (Ein- und Ausgabe dort).</summary>
    async Task ImTerminalAusfuehren(string code)
    {
        int nr = LaufStart();
        TabAusgabe.IsChecked = true;
        aufteilung?.ZeigeAusgabe();
        Status("Starte Node.js im externen Terminal …", "TextMittel");
        var token = laufCts.Token;
        string ordner = null;
        try
        {
            ordner = Directory.CreateTempSubdirectory(Produkt.Name + "-Terminal-").FullName;
            string datei = Path.Combine(ordner, CodeAusfuehrer.Dateiname);
            await File.WriteAllTextAsync(datei, code, new UTF8Encoding(false), token);

            using var prozess = Process.Start(NodeUmgebung.TerminalStartInfo(datei)) ?? throw new InvalidOperationException("Das Terminal konnte nicht gestartet werden.");
            Status("Externes Terminal geöffnet. Ausgabe und Eingabe erfolgen dort.", "Akzent");
            using var abbruch = token.Register(() =>
            {
                try { prozess.Kill(entireProcessTree: true); }
                catch (InvalidOperationException) { }
                catch (System.ComponentModel.Win32Exception ex) { Fortschritt.Protokoll(ex, "Externes Terminal stoppen"); }
            });
            await prozess.WaitForExitAsync();
            token.ThrowIfCancellationRequested();
            if (nr != laufNr) return;

            fortschritt.Ausfuehrungen++;
            if (editorSchluessel == "spielwiese") fortschritt.SpielwieseLaeufe++;
            if (prozess.ExitCode == 0) fortschritt.ErfolgreicheLaeufe++;
            fortschritt.Speichern();
            PruefeErfolge();
            Status($"Externes Terminal geschlossen · Exitcode {prozess.ExitCode}", prozess.ExitCode == 0 ? "Gruen" : "Gelb");
        }
        catch (OperationCanceledException)
        {
            if (nr == laufNr) Status("Externes Terminal gestoppt.", "TextGedimmt");
        }
        catch (Exception ex)
        {
            Fortschritt.Protokoll(ex, "Externes Terminal");
            if (nr == laufNr) Status("Externes Terminal: " + ex.Message, "Rot");
        }
        finally
        {
            TemporaerenOrdnerLoeschen(ordner);
            LaufEnde();
        }
    }

    static void TemporaerenOrdnerLoeschen(string ordner)
    {
        if (ordner == null) return;
        try { Directory.Delete(ordner, recursive: true); }
        catch (IOException) { }
        catch (UnauthorizedAccessException) { }
    }
}
