using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

/// <summary>
/// Autovervollständigung mit dem TypeScript-Sprachdienst – Verhalten wie IntelliSense in Visual Studio:
/// alphabetische Liste, gefiltert, bester Treffer vorausgewählt, eigene Variablen/Funktionen dabei,
/// Codeausschnitte (cl, for, if, fun, while). Braucht Node.js und TypeScript (JSLAB_NODE oder node-laufzeit).
/// </summary>
[Collection("Jedi")]
public class VervollstaendigungTests
{
    static async Task<VervollstaendigungsListe> An(string code, char? zeichen = null)
    {
        int pos = code.IndexOf('|');
        Assert.True(pos >= 0, "Testcode braucht | als Cursor");
        var l = await Vervollstaendigung.Standard.VorschlaegeAsync(code.Remove(pos, 1), pos, zeichen);
        Assert.NotNull(l);
        return l!;
    }

    static Task<VervollstaendigungsListe?> Roh(string code, char? zeichen = null)
    {
        int pos = code.IndexOf('|');
        return Vervollstaendigung.Standard.VorschlaegeAsync(code.Remove(pos, 1), pos, zeichen);
    }

    static Vorschlag? Finde(VervollstaendigungsListe? l, string anzeige) => l?.Vorschlaege.FirstOrDefault(v => v.Anzeige == anzeige);

    [Fact]
    public async Task Eigene_Variable_ist_dabei_und_vorausgewaehlt()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("const alter = 31\nconst name = \"Lena\"\nconsole.log(a|)", 'a');
        var alter = Finde(l, "alter");
        Assert.NotNull(alter);
        Assert.True(alter!.Eigen);
        Assert.Equal(VorschlagArt.Variable, alter.Art);
        Assert.Equal("eigene Variable", alter.ArtText);
        Assert.Equal("alter", l.Filtern("al").Auswahl?.Anzeige);
        Assert.NotNull(Finde(l, "Array"));
        Assert.False(Finde(l, "Array")!.Eigen);
    }

    [Theory]
    [InlineData("const stadt = \"Berlin\"\ns|", 's', "sta", "stadt")]
    [InlineData("let summe = 0\nfor (let i = 0; i < 3; i++) {\n    su|", 's', "su", "summe")]
    [InlineData("function verdopple(wert) {\n    return w|", 'w', "we", "wert")]
    [InlineData("function verdopple(wert) {\n    return wert * 2\n}\n\nconsole.log(ver|)", 'v', "verd", "verdopple")]
    [InlineData("class Tier {\n}\n\nT|", 'T', "Ti", "Tier")]
    [InlineData("c|", 'c', "conso", "console")]
    [InlineData("const name = \"x\"\nname.t|", 't', "toU", "toUpperCase")]
    [InlineData("const zahlen = [3, 1]\nzahlen.|", '.', "pu", "push")]
    public async Task Vorauswahl_wie_Visual_Studio(string code, char? zeichen, string getippt, string erwartet)
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An(code, zeichen);
        var f = l.Filtern(getippt);
        Assert.Equal(erwartet, f.Auswahl?.Anzeige);
        Assert.Contains(f.Auswahl!, f.Sichtbar);
    }

    [Fact]
    public async Task Liste_ist_alphabetisch_und_gefiltert()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("const stadt = \"Berlin\"\ns|", 's');
        var sortiert = l.Vorschlaege.Select(v => v.SortText).OrderBy(x => x, StringComparer.OrdinalIgnoreCase).ThenBy(x => x, StringComparer.Ordinal);
        Assert.Equal(sortiert, l.Vorschlaege.Select(v => v.SortText));
        var f = l.Filtern("st");
        Assert.All(f.Sichtbar, v => Assert.NotNull(VervollstaendigungsListe.Trefferart(v.FilterText, "st")));
        Assert.Contains(f.Sichtbar, v => v.Anzeige == "stadt");
        Assert.Equal("stadt", l.Filtern("sta").Auswahl?.Anzeige);
    }

    [Fact]
    public async Task Nach_dem_Punkt_kommen_Methoden_des_Typs()
    {
        var l = await An("const name = \"Lena\"\nname.|", '.');
        var upper = Finde(l, "toUpperCase");
        Assert.NotNull(upper);
        Assert.Equal(VorschlagArt.Methode, upper!.Art);
        Assert.Null(Finde(l, "console"));
        Assert.Null(Finde(l, "if"));
        Assert.Contains("toUpperCase", await upper.BeschreibungAsync());
        Assert.DoesNotContain(l.Filtern("").Sichtbar, v => v.Anzeige.StartsWith('_'));
    }

    [Fact]
    public async Task Module_aus_der_Standardbibliothek()
    {
        var l = await An("Math.|", '.');
        Assert.NotNull(Finde(l, "sqrt"));
        Assert.NotNull(Finde(l, "PI"));
    }

    [Fact]
    public async Task Keine_Vorschlaege_in_Strings_Kommentaren_und_Zahlen()
    {
        Assert.Null(await Roh("console.log(\"Hallo a|\")", 'a'));
        Assert.Null(await Roh("// ein Kommentar a|", 'a'));
        Assert.Null(await Roh("const x = 3.|", '.'));
        Assert.Null(await Roh("const ne|", 'e'));
        Assert.Null(await Roh("function ne|", 'e'));
    }

    [Fact]
    public async Task Neuer_Name_nach_for_ist_nur_Vorschlagsmodus()
    {
        Assert.Null(await Roh("for (const z|", 'z'));
    }

    [Fact]
    public async Task Zuletzt_benutzter_Eintrag_gewinnt_bei_Gleichstand()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("let zahl1 = 1\nlet zahl2 = 2\nconsole.log(z|)", 'z');
        Assert.Equal("zahl1", l.Filtern("zah").Auswahl?.Anzeige);
        Vervollstaendigung.Benutzt(l.Vorschlaege.First(v => v.Anzeige == "zahl2"));
        Assert.Equal("zahl2", l.Filtern("zah").Auswahl?.Anzeige);
        Assert.Equal("zahl1", l.Filtern("zahl1").Auswahl?.Anzeige);   // exakter Treffer schlägt „zuletzt benutzt“
        Vervollstaendigung.ZuletztVergessen();
    }

    [Fact]
    public async Task Genau_getipptes_Kuerzel_waehlt_den_Ausschnitt()
    {
        Vervollstaendigung.ZuletztVergessen();
        var l = await An("c|", 'c');
        var cl = l.Filtern("cl").Auswahl;
        Assert.Equal(VorschlagArt.Codeausschnitt, cl?.Art);
        Assert.Equal("console", l.Filtern("conso").Auswahl?.Anzeige);
    }

    [Fact]
    public async Task Codeausschnitte_stehen_in_der_Liste_nur_am_Anweisungsanfang()
    {
        var l = await An("c|", 'c');
        var ausschnitt = l.Vorschlaege.FirstOrDefault(v => v.Art == VorschlagArt.Codeausschnitt && v.Anzeige == "cl");
        Assert.NotNull(ausschnitt);
        Assert.Contains("console.log", await ausschnitt!.BeschreibungAsync());
        // „for“ ist auch ein Schlüsselwort: in der Liste steht es einmal, Tab Tab erweitert trotzdem
        var f = await An("f|", 'f');
        Assert.Single(f.Vorschlaege, v => v.Anzeige == "for");
        Assert.True(Codeausschnitte.KannErweitern("for", 3, out _, out _));
        var mitten = await An("const x = c|", 'c');
        Assert.DoesNotContain(mitten.Vorschlaege, v => v.Art == VorschlagArt.Codeausschnitt);
    }

    [Fact]
    public async Task Abbrechbar_und_parallel()
    {
        using var cts = new CancellationTokenSource();
        cts.Cancel();
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() =>
            Vervollstaendigung.Standard.VorschlaegeAsync("Math.", 5, '.', cts.Token));
        var aufgaben = Enumerable.Range(0, 6).Select(_ => An("Math.|", '.')).ToArray();
        foreach (var r in await Task.WhenAll(aufgaben)) Assert.NotNull(Finde(r, "sqrt"));
    }

    // ---------------- ohne Jedi ----------------

    [Theory]
    [InlineData("print", "print", 0)]
    [InlineData("print", "Print", 1)]
    [InlineData("print", "pri", 2)]
    [InlineData("isinstance", "isin", 2)]
    [InlineData("vorname_kunde", "vk", 4)]
    [InlineData("vorname_kunde", "kunde", 5)]
    [InlineData("StringBuilder", "SB", 4)]
    [InlineData("print", "xyz", null)]
    public void Trefferarten(string kandidat, string muster, int? rang) =>
        Assert.Equal(rang, VervollstaendigungsListe.Trefferart(kandidat, muster));
}

public class CodeausschnittTests
{
    [Fact]
    public void Cl_wird_zu_console_log_mit_Cursor_in_den_Klammern()
    {
        string code = "    cl";
        Assert.True(Codeausschnitte.KannErweitern(code, code.Length, out var a, out int start));
        Assert.Equal(4, start);
        var (text, cursor, felder) = a!.Erweitere();
        Assert.Equal("console.log()", text);
        Assert.Equal("console.log(".Length, cursor);
        Assert.Empty(felder);
    }

    [Fact]
    public void For_hat_Felder_und_Einrueckung()
    {
        var (text, cursor, felder) = Codeausschnitte.Finde("for")!.Erweitere("    ", "    ");
        Assert.Contains("for (let i = 0; i < 10; i++)", text);
        Assert.Equal(2, felder.Count);
        Assert.Equal("i", text.Substring(felder[0].Start, felder[0].Laenge));
        Assert.Equal("10", text.Substring(felder[1].Start, felder[1].Laenge));
        Assert.True(cursor > 0 && cursor < text.Length);
    }

    [Theory]
    [InlineData("cl"), InlineData("inp"), InlineData("for"), InlineData("fore"), InlineData("if"), InlineData("elif"), InlineData("else"),
     InlineData("ife"), InlineData("while"), InlineData("fun"), InlineData("try"), InlineData("class"), InlineData("arr")]
    public async Task Jeder_Ausschnitt_ergibt_gueltigen_JavaScript_Code(string kuerzel)
    {
        var (text, _, _) = Codeausschnitte.Finde(kuerzel)!.Erweitere();
        string code = text + "\n";
        code = kuerzel switch
        {
            "elif" or "else" => "if (true) {\n}\n" + code,
            _ => code,
        };
        var meldungen = await CodeAusfuehrer.SyntaxPruefenAsync(code);
        Assert.True(meldungen.Count == 0, kuerzel + ":\n" + code + "\n" + string.Join("; ", meldungen.Select(m => m.Anzeige)));
    }

    [Theory]
    [InlineData("const x = cl", false)]
    [InlineData("clx", false)]
    [InlineData("// cl", false)]
    [InlineData("const s = \"cl\"", false)]
    [InlineData("  if", true)]
    [InlineData("fun", true)]
    [InlineData("    while", true)]
    public void Erweitern_nur_wo_es_passt(string code, bool erwartet) =>
        Assert.Equal(erwartet, Codeausschnitte.KannErweitern(code, code.Length, out _, out _));

    [Fact]
    public void Tab_mitten_im_Wort_erweitert_nicht()
    {
        Assert.False(Codeausschnitte.KannErweitern("clx", 2, out _, out _));
        Assert.False(Codeausschnitte.KannErweitern("", 0, out _, out _));
    }
}
