using System.Text.Json.Nodes;
using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

public class KiHilfeTests
{
    static KiAnfrage Anfrage(bool loesung = false) =>
        new("Gib Hallo aus.", "console.log(\"Hi\")", "Hallo", "Hi", "Zeile 1 stimmt nicht.", loesung, "0.1.0");

    [Fact]
    public void Json_enthaelt_alle_Felder_und_Modus()
    {
        var o = JsonNode.Parse(KiHilfe.Json(Anfrage()))!.AsObject();
        Assert.Equal("hint", (string)o["mode"]!);
        Assert.Equal("Programmiersprache: JavaScript\nGib Hallo aus.", (string)o["task"]!);
        Assert.Equal("javascript", (string)o["language"]!);
        Assert.Equal("Hi", (string)o["actual"]!);
        Assert.Equal("", (string)o["website"]!);
        Assert.Equal("solution", (string)JsonNode.Parse(KiHilfe.Json(Anfrage(true)))!["mode"]!);
    }

    [Fact]
    public void Json_enthaelt_Hinweisstufe_und_bisherige_Hinweise()
    {
        var o = JsonNode.Parse(KiHilfe.Json(Anfrage() with { Stufe = 2, Bisher = "1: Schau auf die Ausgabe." }))!.AsObject();
        Assert.Equal(2, (int)o["level"]!);
        Assert.Equal("1: Schau auf die Ausgabe.", (string)o["previous"]!);
        Assert.Equal(1, (int)JsonNode.Parse(KiHilfe.Json(Anfrage()))!["level"]!);
        Assert.Equal(5, (int)JsonNode.Parse(KiHilfe.Json(Anfrage() with { Stufe = 99 }))!["level"]!);
    }

    [Fact]
    public void Antwort_mit_Zeilen_wird_ausgewertet()
    {
        var r = KiHilfe.AntwortAuswerten(200, "{\"ok\":true,\"text\":\"Schau genau hin.\",\"lines\":[3,4,4,0]}");
        Assert.True(r.Erfolg);
        Assert.Equal("Schau genau hin.", r.Text);
        Assert.Equal(new[] { 3, 4 }, r.Zeilen);
        Assert.Null(KiHilfe.AntwortAuswerten(200, "{\"ok\":true,\"text\":\"Hinweis\"}").Zeilen);
    }

    [Fact]
    public void Json_kennt_Modus_erklaeren_und_Nachfrage()
    {
        var o = JsonNode.Parse(KiHilfe.Json(Anfrage() with { Modus = "ask", Frage = "Was heißt Ausgabe?" }))!.AsObject();
        Assert.Equal("ask", (string)o["mode"]!);
        Assert.Equal("Was heißt Ausgabe?", (string)o["question"]!);
        Assert.Equal("explain", (string)JsonNode.Parse(KiHilfe.Json(Anfrage() with { Modus = "explain" }))!["mode"]!);
        Assert.Equal("hint", (string)JsonNode.Parse(KiHilfe.Json(Anfrage()))!["mode"]!);
    }

    [Fact]
    public void Lange_Texte_werden_gekuerzt()
    {
        string lang = new('a', KiHilfe.MaxCode + 500);
        string k = KiHilfe.Kuerzen(lang, KiHilfe.MaxCode);
        Assert.StartsWith(new string('a', KiHilfe.MaxCode), k);
        Assert.EndsWith("[… gekürzt]", k);
        Assert.Equal("kurz", KiHilfe.Kuerzen("  kurz  ", 100));
    }

    [Fact]
    public void Antwort_wird_ausgewertet()
    {
        var ok = KiHilfe.AntwortAuswerten(200, "{\"ok\":true,\"text\":\" Schau auf Zeile 1. \"}");
        Assert.True(ok.Erfolg);
        Assert.Equal("Schau auf Zeile 1.", ok.Text);

        var fehler = KiHilfe.AntwortAuswerten(429, "{\"ok\":false,\"error\":\"Zu viele Anfragen.\"}");
        Assert.False(fehler.Erfolg);
        Assert.Equal("Zu viele Anfragen.", fehler.Text);

        Assert.Contains("nicht eingerichtet", KiHilfe.AntwortAuswerten(404, "<html>").Text);
        Assert.Contains("nicht lesbar", KiHilfe.AntwortAuswerten(200, "kein json").Text);
        Assert.False(KiHilfe.AntwortAuswerten(200, "{\"ok\":true,\"text\":\"\"}").Erfolg);
        Assert.Contains("500", KiHilfe.AntwortAuswerten(500, "").Text);
    }
}
