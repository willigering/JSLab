using System.Text.RegularExpressions;

namespace JSLab.Engine;

/// <summary>Kurze Anfänger-Tipps zu häufigen JavaScript-Fehlern, auf Deutsch.</summary>
public static class Hinweise
{
    static string Name(string text, string muster)
    {
        var m = Regex.Match(text ?? "", muster);
        return m.Success ? m.Groups[1].Value : "";
    }

    public static string SyntaxText(string typ, string text)
    {
        string t = text ?? "";
        string deutsch = typ switch
        {
            _ when t.Contains("Unexpected end of input") => "Der Code bricht mitten in einem Ausdruck ab – oft fehlt eine Klammer ) ] } oder ein Anführungszeichen.",
            _ when t.Contains("Unexpected token") || t.Contains("Unexpected identifier") => "Hier steht ein Zeichen, das an dieser Stelle nicht passt.",
            _ when t.Contains("missing )") => "Hier fehlt eine schließende Klammer ).",
            _ when t.Contains("Invalid or unexpected token") => "Hier steht ein Zeichen, das JavaScript nicht kennt (z. B. typografische Anführungszeichen „ “).",
            _ when t.Contains("Missing initializer") => "const und let brauchen sofort einen Wert.",
            _ when t.Contains("Unexpected reserved word") => "Dieses Wort ist in JavaScript reserviert und darf hier nicht als Name stehen.",
            _ when t.Contains("Unterminated string") || t.Contains("Invalid string") => "Ein Text wird nicht geschlossen – es fehlt ein Anführungszeichen.",
            _ => "",
        };
        return deutsch.Length > 0 ? $"{deutsch} ({typ}: {t})" : $"{typ}: {t}";
    }

    public static string? FuerSyntaxFehler(string typ, string text)
    {
        string t = text ?? "";
        if (t.Contains("Unexpected end of input") || t.Contains("missing )") || t.Contains("Unexpected token"))
            return "Zähle Klammern und geschweifte Klammern: zu jedem ( gehört ein ), zu jedem { ein }.";
        if (t.Contains("Invalid or unexpected token"))
            return "Schreib Anführungszeichen direkt im Editor neu: \" statt „ oder “.";
        if (t.Contains("Missing initializer"))
            return "Schreib hinter const oder let sofort ein = und einen Wert, z. B. const name = \"Lena\".";
        if (t.Contains("Unterminated") || t.Contains("string"))
            return "Jeder Text braucht ein Anführungszeichen am Anfang und am Ende: \"Hallo\".";
        return "Prüfe die markierte Zeile und die Zeile davor auf fehlende Klammern, Anführungszeichen oder Kommas.";
    }

    public static string? FuerWarnung(string text) => null;

    public static (string Text, string? Tipp) FuerLaufzeitFehler(string typ, string text, bool eingabeAufgebraucht)
    {
        string original = string.IsNullOrEmpty(text) ? typ : $"{typ}: {text}";
        switch (typ)
        {
            case "EOFError" when eingabeAufgebraucht:
                return ("Dein Programm wollte mehr Eingaben lesen, als vorhanden waren (input() bekam keine Zeile mehr).",
                    "Schreib die Eingaben vorab ins Feld „Eingabe“ – eine Zeile pro input().");
            case "ReferenceError":
            {
                string n = Name(text, @"^(\S+) is not defined");
                return (n.Length > 0 ? $"Den Namen „{n}“ kennt JavaScript (noch) nicht. ({original})" : $"Unbekannter Name. ({original})",
                    "Tippfehler? Groß- und Kleinschreibung zählt (console, nicht Console). Variablen brauchen let oder const, bevor du sie benutzt. Texte gehören in Anführungszeichen.");
            }
            case "TypeError" when text.Contains("is not a function"):
                return ($"Hier wird etwas wie eine Funktion aufgerufen, das keine ist. ({original})",
                    "Prüfe den Namen. console.log schreibt in die Konsole – mit Punkt und Klammern.");
            case "TypeError" when text.Contains("Cannot read properties of undefined") || text.Contains("Cannot read properties of null"):
                return ($"Du greifst auf etwas zu, das es gerade nicht gibt (undefined oder null). ({original})",
                    "Prüfe, ob die Variable schon einen Wert hat und ob der Index in der Liste existiert.");
            case "TypeError" when text.Contains("Assignment to constant"):
                return ($"const kann man nicht nachträglich ändern. ({original})", "Nimm let, wenn der Wert sich später ändern soll.");
            case "TypeError":
                return ($"Falscher Datentyp für diese Operation. ({original})",
                    "input() liefert Text. Zum Rechnen brauchst du Number(input()).");
            case "RangeError" when text.Contains("call stack"):
                return ($"Zu tiefe Verschachtelung: Eine Funktion ruft sich (fast) endlos selbst auf. ({original})",
                    "Jede Funktion, die sich selbst aufruft, braucht eine Bedingung, die irgendwann aufhört.");
            case "RangeError":
                return ($"Ein Wert liegt außerhalb des erlaubten Bereichs. ({original})", null);
            case "SyntaxError":
                return ($"Ungültige Syntax. ({original})", FuerSyntaxFehler(typ, text));
            default:
                return (original, null);
        }
    }
}
