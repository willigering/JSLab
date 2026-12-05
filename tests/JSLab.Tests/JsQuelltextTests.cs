using System.Text.RegularExpressions;
using System.Xml.Linq;
using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

/// <summary>Der kleine JavaScript-Scanner (Strings, Kommentare, Klammern, Zeilen) und die Prüf-Helfer darauf.</summary>
public class JsQuelltextTests
{
    [Theory]
    [InlineData("console.log(\"a // b\")  // Kommentar|", true)]
    [InlineData("console.log(\"a // b|\")", true)]
    [InlineData("console.log(\"a\")|", false)]
    [InlineData("const s = `Hallo ${name|}`", false)]
    [InlineData("const s = `Hallo |`", true)]
    [InlineData("const s = `Zeile\nnoch|`", true)]
    [InlineData("// nur Kommentar|", true)]
    [InlineData("const x = 1|", false)]
    [InlineData("console.log(\"offen|", true)]
    public void String_oder_Kommentar(string code, bool erwartet)
    {
        int pos = code.IndexOf('|');
        Assert.Equal(erwartet, JsQuelltext.InStringOderKommentar(code.Remove(pos, 1), pos));
    }

    [Fact]
    public void Kommentare_entfernen_laesst_Strings_stehen()
    {
        string code = "console.log(\"// kein Kommentar\")  // weg\n// ganze Zeile weg\nconst x = 1\n";
        string ohne = JsQuelltext.OhneKommentare(code);
        Assert.Contains("\"// kein Kommentar\"", ohne);
        Assert.DoesNotContain("weg", ohne);
        Assert.Contains("const x = 1", ohne);
    }

    [Fact]
    public void Logische_Zeilen_verbinden_Klammern_und_Backslash()
    {
        string code = "console.log(1,\n      2)\nconst x = 1 +\n    2\n\n// Kommentar\nconst y = [\n  3,\n]\n";
        var a = JsQuelltext.Anweisungen(code).Select(z => Regex.Replace(z, @"\s+", " ").Trim()).Where(z => z.Length > 0).ToList();
        Assert.Equal(new[] { "console.log(1, 2)", "const x = 1 +", "2", "const y = [ 3, ]" }, a);
    }

    [Fact]
    public void Klammerebenen_ignorieren_Strings_und_Kommentare()
    {
        string code = "console.log(\"(\")  // )\nf(a[1])";
        var ebenen = JsQuelltext.Klammerebenen(code);
        Assert.Equal(0, ebenen[code.IndexOf('(')]);
        Assert.False(ebenen.ContainsKey(code.IndexOf("\"(\"") + 1));     // Klammer im String zählt nicht
        Assert.Equal(1, ebenen[code.IndexOf('[')]);
    }

    [Theory]
    [InlineData("console.log(\"8760\")", true)]
    [InlineData("console.log('a', \"b\")", true)]
    [InlineData("console.log()", true)]
    [InlineData("console.log(8760)", true)]
    [InlineData("console.log(365 * 24)", false)]
    [InlineData("console.log(`${x}`)", false)]
    [InlineData("console.log(`fest`)", true)]
    [InlineData("console.log(name)", false)]
    [InlineData("x = 3", false)]
    public void Nur_feste_Ausgabe(string anweisung, bool erwartet) =>
        Assert.Equal(erwartet, AufgabenPruefer.NurFesteAusgabe(anweisung));
}

/// <summary>Syntaxhervorhebung (Ressourcen/JavaScriptDunkel.xshd): gültiges XML, alle Regex kompilieren, Farben wie im Design.</summary>
public class SyntaxfarbenTests
{
    static string Xshd()
    {
        var d = new DirectoryInfo(AppContext.BaseDirectory);
        while (d != null && !File.Exists(Path.Combine(d.FullName, "JSLab.sln"))) d = d.Parent;
        return File.ReadAllText(Path.Combine(d!.FullName, "src", "JSLab", "Ressourcen", "JavaScriptDunkel.xshd"));
    }

    [Fact]
    public void Alle_Regex_kompilieren()
    {
        var doc = XDocument.Parse(Xshd());
        XNamespace ns = "http://icsharpcode.net/sharpdevelop/syntaxdefinition/2008";
        Assert.StartsWith("JavaScript", (string?)doc.Root!.Attribute("name"));
        int n = 0;
        foreach (var e in doc.Descendants())
            foreach (var attr in new[] { "begin", "end" })
                if (e.Attribute(attr) is { } a) { _ = new Regex(a.Value); n++; }
        foreach (var r in doc.Descendants(ns + "Rule")) { _ = new Regex(r.Value.Trim()); n++; }
        Assert.True(n > 5);
    }

    [Fact]
    public void Schluesselwoerter_und_Farben()
    {
        string x = Xshd();
        foreach (var w in new[] { "function", "class", "const", "let", "import", "true", "false", "null", "if", "else", "while", "for", "return", "console", "input" })
            Assert.Contains($"<Word>{w}</Word>", x);
        Assert.Contains("#F7DF1E", x, StringComparison.OrdinalIgnoreCase);
        Assert.DoesNotContain("<Word>foreach</Word>", x);
    }
}

/// <summary>KI-Hilfe und Feedback tragen Sprache und App mit – der gemeinsame Server kann so JavaScript, Python und C# unterscheiden.</summary>
public class SpracheImServerTests
{
    static KiAnfrage Anfrage() => new("Gib 8760 aus.", "console.log(8760)", "8760", "8760", "Hinweis", false, "0.1.0");

    [Fact]
    public void Ki_Json_sagt_JavaScript()
    {
        var o = System.Text.Json.Nodes.JsonNode.Parse(KiHilfe.Json(Anfrage()))!.AsObject();
        Assert.Equal("javascript", (string?)o["language"]);
        Assert.Equal(Produkt.Name, (string?)o["app"]);
        Assert.StartsWith("Programmiersprache: JavaScript", (string?)o["task"]);
    }

    [Fact]
    public void Feedback_Json_nennt_die_App()
    {
        var d = new FeedbackDaten("Idee", "Text", "", "0.1.0", "Windows 11");
        using var doc = System.Text.Json.JsonDocument.Parse(Feedback.Json(d));
        Assert.Equal(Produkt.Name, doc.RootElement.GetProperty("app").GetString());
    }

    [Fact]
    public void Produkt_Konstanten()
    {
        Assert.Equal("JSLab", Produkt.Name);
        Assert.Equal("JS", Produkt.Kuerzel);
        Assert.Equal("javascript", Produkt.SprachKennung);
        Assert.Equal("JSLab", Produkt.DatenOrdner);
        Assert.Contains("Willi Gering", Produkt.Entwickler);
    }
}
