using System.Diagnostics;
using System.Security.Cryptography;
using System.Text;

namespace JSLab.Engine;

/// <summary>
/// Wo das mitgelieferte Node.js liegt und wie es gestartet wird. Die App bringt das offizielle
/// Windows-Zip der aktuellen LTS-Version im Unterordner „node“ mit (plus TypeScript für die
/// Autovervollständigung). Die Hilfsskripte stecken in der exe und werden in einen Cache geschrieben.
/// </summary>
public static class NodeUmgebung
{
    /// <summary>Umgebungsvariable, um ein anderes Node.js zu benutzen (Tests).</summary>
    public const string PfadVariable = "JSLAB_NODE";
    /// <summary>Ordner oder Paketpfad von TypeScript, falls es nicht neben node.exe liegt.</summary>
    public const string TypeScriptVariable = "JSLAB_TYPESCRIPT";
    public const string Unterordner = "node";

    static string? festerPfad;

    /// <summary>Nur für Tests: Node-Pfad direkt setzen.</summary>
    public static void PfadSetzen(string? pfad) => festerPfad = pfad;

    /// <summary>Pfad zu node.exe (oder null).</summary>
    public static string? NodePfad()
    {
        if (!string.IsNullOrEmpty(festerPfad)) return festerPfad;
        string? env = Environment.GetEnvironmentVariable(PfadVariable);
        if (!string.IsNullOrWhiteSpace(env)) return env;
        string basis = AppContext.BaseDirectory;
        string p = Path.Combine(basis, Unterordner, "node.exe");
        if (File.Exists(p)) return p;
        return null;
    }

    public static bool Vorhanden => NodePfad() is { } p && File.Exists(p);

    public const string FehltText = "Das mitgelieferte Node.js wurde nicht gefunden (Ordner „node“ neben der App). Bitte lade die App neu herunter und entpacke die ZIP-Datei vollständig.";

    static readonly object sperre = new();
    static string? skriptOrdner;

    public static string SkriptOrdner()
    {
        lock (sperre)
        {
            if (skriptOrdner != null && Directory.Exists(skriptOrdner)) return skriptOrdner;
            var dateien = new[] { "ausfuehren.js", "ts_dienst.js" }.ToDictionary(n => n, Skript);
            string hash = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(string.Concat(dateien.Values))))[..12].ToLowerInvariant();
            string basis = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            if (string.IsNullOrEmpty(basis)) basis = Path.GetTempPath();
            string ordner = Path.Combine(basis, Produkt.DatenOrdner, "laufzeit", hash);
            Directory.CreateDirectory(ordner);
            foreach (var (name, inhalt) in dateien)
            {
                string ziel = Path.Combine(ordner, name);
                if (File.Exists(ziel) && File.ReadAllText(ziel) == inhalt) continue;
                string tmp = ziel + "." + Guid.NewGuid().ToString("N") + ".tmp";
                File.WriteAllText(tmp, inhalt, new UTF8Encoding(false));
                File.Move(tmp, ziel, overwrite: true);
            }
            return skriptOrdner = ordner;
        }
    }

    public static string ArbeitsOrdner()
    {
        string basis = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
        if (string.IsNullOrEmpty(basis)) basis = Path.GetTempPath();
        string ordner = Path.Combine(basis, Produkt.DatenOrdner, "programme");
        Directory.CreateDirectory(ordner);
        return ordner;
    }

    internal static string Skript(string name)
    {
        using var s = typeof(NodeUmgebung).Assembly.GetManifestResourceStream("JSLab.Node." + name)
            ?? throw new InvalidOperationException("Eingebettetes Skript fehlt: " + name);
        using var r = new StreamReader(s, Encoding.UTF8);
        return r.ReadToEnd();
    }

    public static ProcessStartInfo StartInfo(string arbeitsordner, params string[] argumente)
    {
        string node = NodePfad() ?? throw new FileNotFoundException(FehltText);
        var si = new ProcessStartInfo(node)
        {
            UseShellExecute = false,
            CreateNoWindow = true,
            RedirectStandardInput = true,
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            StandardOutputEncoding = new UTF8Encoding(false),
            StandardErrorEncoding = new UTF8Encoding(false),
            StandardInputEncoding = new UTF8Encoding(false),
            WorkingDirectory = arbeitsordner,
        };
        foreach (string a in argumente) si.ArgumentList.Add(a);
        UmgebungSetzen(si, node);
        return si;
    }

    static void UmgebungSetzen(ProcessStartInfo si, string node)
    {
        string? ts = Environment.GetEnvironmentVariable(TypeScriptVariable);
        if (string.IsNullOrWhiteSpace(ts))
        {
            string neben = Path.Combine(Path.GetDirectoryName(node) ?? "", "node_modules", "typescript");
            if (Directory.Exists(neben)) ts = neben;
        }
        if (!string.IsNullOrWhiteSpace(ts)) si.Environment[TypeScriptVariable] = ts;
        si.Environment["NODE_DISABLE_COLORS"] = "1";
        si.Environment.Remove("NODE_OPTIONS");
    }

    public static ProcessStartInfo TerminalStartInfo(string codeDatei)
    {
        string node = NodePfad() ?? throw new FileNotFoundException(FehltText);
        var si = new ProcessStartInfo(node)
        {
            UseShellExecute = false,
            CreateNoWindow = false,
            WorkingDirectory = ArbeitsOrdner(),
        };
        si.ArgumentList.Add(Path.Combine(SkriptOrdner(), "ausfuehren.js"));
        si.ArgumentList.Add("--terminal");
        si.ArgumentList.Add(codeDatei);
        UmgebungSetzen(si, node);
        return si;
    }

    static string? version;

    public static string Version()
    {
        if (version != null) return version;
        try
        {
            var si = StartInfo(Path.GetTempPath(), "-p", "process.versions.node");
            using var p = Process.Start(si)!;
            p.StandardInput.Close();
            string v = p.StandardOutput.ReadToEnd().Trim();
            p.WaitForExit(5000);
            return version = v.Length > 0 ? v : "?";
        }
        catch { return "?"; }
    }
}
