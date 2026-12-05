namespace JSLab.Engine;

/// <summary>Ebenen der Klammern für die Klammerfarben im Editor (Python-Variante, ohne Roslyn).</summary>
public static class Klammerpaare
{
    public static Dictionary<int, int> Ebenen(string code, CancellationToken ct = default) => JsQuelltext.Klammerebenen(code ?? "", ct);
}
