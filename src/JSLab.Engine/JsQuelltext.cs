using System.Text;

namespace JSLab.Engine;

/// <summary>Art eines Abschnitts im JavaScript-Quelltext.</summary>
public enum AbschnittArt { Code, Kommentar, Text }

/// <summary>
/// Kleiner Scanner für JavaScript: Zeilenkommentare (//), Blockkommentare (/* */) und Strings
/// (', ", `). Ausdrücke in Template-Strings (${ … }) zählen als Code. Reicht für Autovervollständigung,
/// Klammerfarben, Codeausschnitte und die Code-Anforderungen der Prüfung.
/// </summary>
public static class JsQuelltext
{
    public readonly record struct Abschnitt(AbschnittArt Art, int Start, int Ende)
    {
        public int Laenge => Ende - Start;
    }

    public static List<Abschnitt> Zerlegen(string code)
    {
        code ??= "";
        var liste = new List<Abschnitt>();
        int n = code.Length, i = 0, codeStart = 0;
        void CodeBis(int ende) { if (ende > codeStart) liste.Add(new(AbschnittArt.Code, codeStart, ende)); }

        while (i < n)
        {
            char c = code[i];
            if (c == '/' && i + 1 < n && code[i + 1] == '/')
            {
                CodeBis(i);
                int ende = code.IndexOf('\n', i);
                if (ende < 0) ende = n;
                liste.Add(new(AbschnittArt.Kommentar, i, ende));
                i = codeStart = ende;
                continue;
            }
            if (c == '/' && i + 1 < n && code[i + 1] == '*')
            {
                CodeBis(i);
                int ende = code.IndexOf("*/", i + 2, StringComparison.Ordinal);
                ende = ende < 0 ? n : ende + 2;
                liste.Add(new(AbschnittArt.Kommentar, i, ende));
                i = codeStart = ende;
                continue;
            }
            if (c is '\'' or '"' or '`')
            {
                CodeBis(i);
                int start = i;
                i++;
                bool fertig = false;
                while (i < n && !fertig)
                {
                    char d = code[i];
                    if (d == '\\') { i += 2; continue; }
                    if (c == '`' && d == '$' && i + 1 < n && code[i + 1] == '{')
                    {
                        liste.Add(new(AbschnittArt.Text, start, i));
                        liste.Add(new(AbschnittArt.Code, i, i + 2));
                        i += 2;
                        int tiefe = 1;
                        int ausdruck = i;
                        while (i < n && tiefe > 0)
                        {
                            if (code[i] is '\'' or '"' or '`')
                            {
                                var innen = Zerlegen(code[i..]);
                                int laenge = innen.Count > 0 && innen[0].Art == AbschnittArt.Text ? innen[0].Laenge : 1;
                                i += Math.Max(1, laenge);
                                continue;
                            }
                            if (code[i] == '{') tiefe++;
                            else if (code[i] == '}') tiefe--;
                            if (tiefe > 0) i++;
                        }
                        if (i > ausdruck) liste.Add(new(AbschnittArt.Code, ausdruck, i));
                        if (i < n && code[i] == '}') { liste.Add(new(AbschnittArt.Code, i, i + 1)); i++; }
                        start = i;
                        continue;
                    }
                    if (d == c) { i++; fertig = true; break; }
                    if (c != '`' && d == '\n') break;
                    i++;
                }
                int textEnde = Math.Min(i, n);
                if (textEnde > start) liste.Add(new(AbschnittArt.Text, start, textEnde));
                codeStart = textEnde;
                continue;
            }
            i++;
        }
        CodeBis(n);
        return liste;
    }

    public static bool InStringOderKommentar(string code, int position)
    {
        foreach (var a in Zerlegen(code))
        {
            if (a.Art == AbschnittArt.Code) continue;
            if (position > a.Start && position < a.Ende) return true;
            if (position == a.Ende && position > a.Start)
            {
                if (a.Art == AbschnittArt.Kommentar) return true;
                if (!StringGeschlossen(code[a.Start..a.Ende])) return true;
            }
        }
        return false;
    }

    static bool StringGeschlossen(string s)
    {
        if (s.Length < 2) return false;
        char c = s[0];
        if (c is not ('\'' or '"' or '`')) return false;
        return s[^1] == c;
    }

    public static string OhneKommentare(string code)
    {
        var sb = new StringBuilder();
        foreach (var a in Zerlegen(code))
            if (a.Art != AbschnittArt.Kommentar) sb.Append(code, a.Start, a.Laenge);
        return sb.ToString();
    }

    public static Dictionary<int, int> Klammerebenen(string code, CancellationToken ct = default)
    {
        var ebenen = new Dictionary<int, int>();
        var offen = new Stack<char>();
        foreach (var a in Zerlegen(code))
        {
            if (a.Art != AbschnittArt.Code) continue;
            for (int i = a.Start; i < a.Ende; i++)
            {
                if ((i & 1023) == 0) ct.ThrowIfCancellationRequested();
                char c = code[i];
                char schluss = c switch { '(' => ')', '[' => ']', '{' => '}', _ => '\0' };
                if (schluss != '\0')
                {
                    ebenen[i] = offen.Count;
                    offen.Push(schluss);
                }
                else if (c is ')' or ']' or '}' && offen.TryPeek(out var erwartet) && erwartet == c)
                {
                    offen.Pop();
                    ebenen[i] = offen.Count;
                }
            }
        }
        return ebenen;
    }

    public static List<string> Anweisungen(string code)
    {
        string ohne = OhneKommentare(code ?? "");
        var abschnitte = Zerlegen(ohne);
        var ergebnis = new List<string>();
        var aktuell = new StringBuilder();
        int tiefe = 0;
        foreach (var a in abschnitte)
        {
            if (a.Art == AbschnittArt.Text) { aktuell.Append(ohne, a.Start, a.Laenge); continue; }
            for (int i = a.Start; i < a.Ende; i++)
            {
                char c = ohne[i];
                if (c is '(' or '[' or '{') tiefe++;
                else if (c is ')' or ']' or '}') tiefe = Math.Max(0, tiefe - 1);
                if (c == '\n' && tiefe == 0)
                {
                    if (aktuell.ToString().Trim().Length > 0) ergebnis.Add(aktuell.ToString().TrimEnd());
                    aktuell.Clear();
                    continue;
                }
                if (c == '\r') continue;
                aktuell.Append(c);
            }
        }
        if (aktuell.ToString().Trim().Length > 0) ergebnis.Add(aktuell.ToString().TrimEnd());
        return ergebnis;
    }
}
