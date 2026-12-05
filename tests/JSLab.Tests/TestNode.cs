using System.Runtime.CompilerServices;
using JSLab.Engine;

namespace JSLab.Tests;

/// <summary>
/// Welches Node.js die Tests benutzen: JSLAB_NODE, sonst node-laufzeit\node.exe, sonst node aus dem PATH.
/// TypeScript liegt im Repo unter node_modules (JSLAB_TYPESCRIPT).
/// </summary>
static class TestNode
{
    [ModuleInitializer]
    internal static void Einrichten()
    {
        string? wurzel = AppContext.BaseDirectory;
        while (wurzel != null && !File.Exists(Path.Combine(wurzel, "JSLab.sln"))) wurzel = Path.GetDirectoryName(wurzel);
        if (wurzel != null)
        {
            string ts = Path.Combine(wurzel, "node_modules", "typescript");
            if (Directory.Exists(ts)) Environment.SetEnvironmentVariable("JSLAB_TYPESCRIPT", ts);
        }

        if (!string.IsNullOrEmpty(Environment.GetEnvironmentVariable("JSLAB_NODE")))
        {
            NodeUmgebung.PfadSetzen(Environment.GetEnvironmentVariable("JSLAB_NODE"));
            return;
        }
        if (wurzel != null && OperatingSystem.IsWindows())
        {
            string eingebettet = Path.Combine(wurzel, "node-laufzeit", "node.exe");
            if (File.Exists(eingebettet)) { NodeUmgebung.PfadSetzen(eingebettet); return; }
        }
        foreach (var ordner in (Environment.GetEnvironmentVariable("PATH") ?? "").Split(Path.PathSeparator))
        {
            string p = Path.Combine(ordner, OperatingSystem.IsWindows() ? "node.exe" : "node");
            if (File.Exists(p)) { NodeUmgebung.PfadSetzen(p); return; }
        }
    }
}
