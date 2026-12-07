using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

/// <summary>JavaScript muss sich in JSLab so verhalten wie in Node.js: Typen, Timer und Fehler aus späteren Schritten.</summary>
public class LaufzeitTests
{
    [Theory]
    [InlineData("console.log([] instanceof Array, ({}) instanceof Object)", "true true")]
    [InlineData("try { null.x } catch (e) { console.log(e instanceof TypeError, e instanceof Error) }", "true true")]
    [InlineData("setTimeout(() => console.log('spaeter'), 10)\nconsole.log('zuerst')", "zuerst\nspaeter")]
    [InlineData("const w = (ms) => new Promise((r) => setTimeout(r, ms))\nasync function f() { await w(5); console.log('fertig') }\nf()", "fertig")]
    [InlineData("const k = structuredClone({ a: [1] })\nconsole.log(k.a instanceof Array)", "true")]
    public async Task Ausgabe_wie_in_Node(string code, string erwartet)
    {
        var lauf = await CodeAusfuehrer.AusfuehrenAsync(code);
        Assert.Equal(Ausgang.Erfolg, lauf.Ausgang);
        Assert.Equal(erwartet, AufgabenPruefer.Normalisieren(lauf.Ausgabe));
    }

    [Theory]
    [InlineData("async function f() { await null; throw new Error('kaputt') }\nf()")]
    [InlineData("setTimeout(() => { throw new Error('kaputt') }, 5)")]
    [InlineData("Promise.reject(new Error('kaputt'))")]
    public async Task Spaete_Fehler_sind_kein_Erfolg(string code)
    {
        var lauf = await CodeAusfuehrer.AusfuehrenAsync(code);
        Assert.NotEqual(Ausgang.Erfolg, lauf.Ausgang);
        Assert.Contains("kaputt", lauf.FehlerText);
    }
}
