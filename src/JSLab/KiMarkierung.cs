using System.Windows;
using System.Windows.Media;
using ICSharpCode.AvalonEdit;
using ICSharpCode.AvalonEdit.Rendering;

namespace JSLab;

/// <summary>
/// Markiert im Editor die Zeilen, auf die sich ein Hinweis der KI bezieht (Hintergrund), und dunkelt auf Wunsch alle anderen Zeilen ab.
/// Die Markierung verschwindet, sobald der Code geändert wird.
/// </summary>
sealed class KiMarkierung : DocumentColorizingTransformer, IBackgroundRenderer
{
    static readonly Brush Abgedunkelt = Ui.Farbe("#FF4F5663");
    static readonly Brush Flaeche = Ui.Farbe("#40FFC857");
    readonly TextEditor editor;
    HashSet<int> zeilen = new();
    bool abdunkeln;

    public KiMarkierung(TextEditor editor)
    {
        this.editor = editor;
        var sicht = editor.TextArea.TextView;
        sicht.BackgroundRenderers.Add(this);
        sicht.LineTransformers.Add(this);
        editor.TextChanged += (_, _) => Loeschen();
    }

    public KnownLayer Layer => KnownLayer.Background;
    public bool HatZeilen => zeilen.Count > 0;

    public bool Abdunkeln
    {
        get => abdunkeln;
        set { abdunkeln = value; Neuzeichnen(); }
    }

    public void Setzen(IEnumerable<int> nummern)
    {
        int anzahl = editor.Document?.LineCount ?? 0;
        zeilen = nummern.Where(n => n >= 1 && n <= anzahl).ToHashSet();
        Neuzeichnen();
    }

    public void Loeschen()
    {
        if (zeilen.Count == 0) return;
        zeilen = new();
        Neuzeichnen();
    }

    void Neuzeichnen()
    {
        var sicht = editor.TextArea.TextView;
        sicht.InvalidateLayer(KnownLayer.Background);
        sicht.Redraw();
    }

    public void Draw(TextView textView, DrawingContext drawingContext)
    {
        if (zeilen.Count == 0 || textView.Document == null || !textView.VisualLinesValid) return;
        foreach (int nummer in zeilen)
        {
            if (nummer > textView.Document.LineCount) continue;
            var zeile = textView.Document.GetLineByNumber(nummer);
            foreach (var r in BackgroundGeometryBuilder.GetRectsForSegment(textView, zeile, true))
                drawingContext.DrawRectangle(Flaeche, null, r);
        }
    }

    protected override void ColorizeLine(ICSharpCode.AvalonEdit.Document.DocumentLine line)
    {
        if (!abdunkeln || zeilen.Count == 0 || zeilen.Contains(line.LineNumber) || line.Length == 0) return;
        ChangeLinePart(line.Offset, line.EndOffset, e => e.TextRunProperties.SetForegroundBrush(Abgedunkelt));
    }
}
