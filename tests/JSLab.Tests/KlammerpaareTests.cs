using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

public sealed class KlammerpaareTests
{
    [Fact]
    public void FaerbtVerschachteltePaareUndIgnoriertStringsUndKommentare()
    {
        const string code = "if (x[0] === \"(\") console.log({ \")\": 1 }) // [ }";
        var farben = Klammerpaare.Ebenen(code);

        // ( [ ] )   ( { } )   – Ebenen 0 1 1 0 0 1 1 0
        Assert.Equal(new[] { 0, 1, 1, 0, 0, 1, 1, 0 }, farben.OrderBy(p => p.Key).Select(p => p.Value));
        Assert.DoesNotContain(code.IndexOf("\"(\"", StringComparison.Ordinal) + 1, farben.Keys);
        Assert.DoesNotContain(code.IndexOf("\")\"", StringComparison.Ordinal) + 1, farben.Keys);
        Assert.DoesNotContain(code.LastIndexOf('['), farben.Keys);
    }

    [Fact]
    public void Template_ueber_mehrere_Zeilen_versteckt_Klammern()
    {
        const string code = "const s = `(\n[`\nf(1)";
        var farben = Klammerpaare.Ebenen(code);
        Assert.Equal(new[] { code.LastIndexOf('('), code.LastIndexOf(')') }, farben.Keys.OrderBy(k => k));
    }
}
