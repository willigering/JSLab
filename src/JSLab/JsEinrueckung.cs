using ICSharpCode.AvalonEdit;
using ICSharpCode.AvalonEdit.Document;
using ICSharpCode.AvalonEdit.Indentation;

namespace JSLab;

/// <summary>
/// Einrückung für JavaScript: Enter übernimmt die Einrückung der Zeile davor.
/// Endet die Zeile mit „{“, kommt eine Ebene (4 Leerzeichen) dazu.
/// </summary>
sealed class JsEinrueckung : DefaultIndentationStrategy
{
    readonly TextEditorOptions optionen;
    public JsEinrueckung(TextEditorOptions optionen) => this.optionen = optionen;

    public override void IndentLine(TextDocument document, DocumentLine line)
    {
        var vorher = line.PreviousLine;
        if (vorher == null) return;
        string text = document.GetText(vorher);
        string einrueckung = new(text.TakeWhile(c => c is ' ' or '\t').ToArray());
        string inhalt = OhneKommentar(text).TrimEnd();
        if (inhalt.EndsWith('{')) einrueckung += optionen.IndentationString;
        var bisher = TextUtilities.GetWhitespaceAfter(document, line.Offset);
        document.Replace(bisher.Offset, bisher.Length, einrueckung, OffsetChangeMappingType.RemoveAndInsert);
    }

    static string OhneKommentar(string zeile)
    {
        char? inString = null;
        for (int i = 0; i < zeile.Length; i++)
        {
            char c = zeile[i];
            if (inString != null)
            {
                if (c == '\\') { i++; continue; }
                if (c == inString) inString = null;
            }
            else if (c is '"' or '\'' or '`') inString = c;
            else if (c == '/' && i + 1 < zeile.Length && zeile[i + 1] == '/') return zeile[..i];
        }
        return zeile;
    }
}
