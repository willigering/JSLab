namespace JSLab.Engine;

/// <summary>Regeln für Tastenkürzel, die ohne Fenster testbar sind.</summary>
public static class Tastenregeln
{
    /// <summary>
    /// Strg+Enter führt das Programm aus (wie in DBeaver und in vielen Editoren), und zwar im Code-Editor und überall, wo kein anderes Textfeld den Fokus hat.
    /// Ein anderes Textfeld (Feedback, Chat, Eingabezeile) behält Strg+Enter für sich.
    /// </summary>
    /// <param name="nurStrg">Genau Strg ist gedrückt, ohne Umschalt oder Alt.</param>
    /// <param name="fokusImEditor">Der Fokus steht im Code-Editor.</param>
    /// <param name="fokusInAnderemTextfeld">Der Fokus steht in einem anderen Textfeld.</param>
    public static bool StrgEnterFuehrtAus(bool nurStrg, bool fokusImEditor, bool fokusInAnderemTextfeld)
        => nurStrg && (fokusImEditor || !fokusInAnderemTextfeld);
}
