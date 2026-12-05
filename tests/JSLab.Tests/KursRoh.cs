using System.Text;
using System.Text.Json;
using JSLab.Engine;

namespace JSLab.Tests;

/// <summary>Liest die Zusatzfelder „alternatives“ und „wrong“ aus den Kurs-JSONs (die App selbst ignoriert sie).</summary>
static class KursRoh
{
    static string Lies(string name, Type t)
    {
        using var s = t.Assembly.GetManifestResourceStream(name)!;
        using var r = new StreamReader(s, Encoding.UTF8);
        return r.ReadToEnd();
    }

    public static JsonDocument Lektionen() => JsonDocument.Parse(Lies(KursLader.RessourcenName, typeof(KursLader)));
    public static JsonDocument Freie() => JsonDocument.Parse(Lies(FreieAufgabenLader.RessourcenName, typeof(FreieAufgabenLader)));

    static IEnumerable<JsonElement> Aufgaben(JsonDocument doc)
    {
        var root = doc.RootElement;
        var gruppen = root.TryGetProperty("lessons", out var l) ? l : root.GetProperty("levels");
        foreach (var g in gruppen.EnumerateArray())
            foreach (var a in g.GetProperty("exercises").EnumerateArray())
                yield return a;
    }

    static List<string> Liste(JsonElement a, string feld) =>
        a.TryGetProperty(feld, out var f) && f.ValueKind == JsonValueKind.Array ? f.EnumerateArray().Select(x => x.GetString()!).ToList() : new();

    public static (List<string> Alternativen, List<string> Falsche) Varianten(JsonDocument doc, string id)
    {
        var a = Aufgaben(doc).Single(x => x.GetProperty("id").GetString() == id);
        return (Liste(a, "alternatives"), Liste(a, "wrong"));
    }
}
