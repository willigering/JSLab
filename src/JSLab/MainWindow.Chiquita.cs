using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Windows;
using System.Windows.Controls;
using GeringDigital.Chiquita;
using JSLab.Engine;

namespace JSLab;

/// <summary>Cheatcode „chiquita“ in der Konsole: verbindet den Code-Chat mit Editor und Ausgabe.</summary>
public partial class MainWindow
{
    void ChiquitaEinrichten() => ChiquitaChat.Anbinden(AusgabeFlaeche, ChiquitaLesen, ChiquitaUebernehmen);

    ChiquitaKontext ChiquitaLesen()
    {
        AusgabeFlush();
        var konsole = new StringBuilder(AusgabeBox.Text);
        var fehler = new StringBuilder();
        ChiquitaTexte(FehlerListe, fehler);
        if (fehler.Length > 0) konsole.Append("\n--- Fehlerliste ---\n").Append(fehler);
        var aufgabe = aktuelleAufgabe?.Id == editorSchluessel ? aktuelleAufgabe
            : freieAufgabe?.Id == editorSchluessel ? freieAufgabe : null;
        string zusatz = "Editor: " + EditorKontext.Text;
        if (aufgabe != null) zusatz += "\nAufgabe: " + aufgabe.Aufgabentext;
        return new ChiquitaKontext("JSLab", Editor.Text, konsole.ToString(), zusatz);
    }

    static void ChiquitaTexte(DependencyObject o, StringBuilder ziel)
    {
        if (o is TextBlock t)
        {
            string text = new System.Windows.Documents.TextRange(t.ContentStart, t.ContentEnd).Text;
            if (!string.IsNullOrWhiteSpace(text)) ziel.AppendLine(text);
        }
        else if (o is TextBox b) ziel.AppendLine(b.Text);
        else
            foreach (var kind in LogicalTreeHelper.GetChildren(o).OfType<DependencyObject>()) ChiquitaTexte(kind, ziel);
    }

    /// <summary>Ersetzt den Editorinhalt so, dass Strg+Z ihn zurückholt.</summary>
    void ChiquitaUebernehmen(string code) => Editor.Document.Text = code.Replace("\n", Environment.NewLine);
}
