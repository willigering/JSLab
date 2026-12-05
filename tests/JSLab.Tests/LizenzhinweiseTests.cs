using System.IO;
using System.Linq;
using System.Xml.Linq;
using Xunit;

namespace JSLab.Tests;

/// <summary>Stellt sicher, dass THIRD-PARTY-NOTICES.txt alle mitgelieferten Komponenten samt Lizenztexten nennt.</summary>
public class LizenzhinweiseTests
{
    static string Wurzel()
    {
        var d = new DirectoryInfo(System.AppContext.BaseDirectory);
        while (d != null && !File.Exists(Path.Combine(d.FullName, "JSLab.sln"))) d = d.Parent;
        Assert.NotNull(d);
        return d!.FullName;
    }

    static string Hinweise() => File.ReadAllText(Path.Combine(Wurzel(), "THIRD-PARTY-NOTICES.txt"));

    [Fact]
    public void Alle_direkten_Pakete_sind_mit_Version_genannt()
    {
        string text = Hinweise();
        foreach (var csproj in new[] { "src/JSLab/JSLab.csproj", "src/JSLab.Engine/JSLab.Engine.csproj" })
        {
            var refs = XDocument.Load(Path.Combine(Wurzel(), csproj)).Descendants("PackageReference");
            foreach (var r in refs)
            {
                string name = (string)r.Attribute("Include")!, version = (string)r.Attribute("Version")!;
                Assert.True(text.Contains(name), $"{name} fehlt");
                Assert.Contains(version, text);
            }
        }
    }

    [Theory]
    [InlineData("Node.js 24.18.0")]
    [InlineData("TypeScript 5.9.3")]
    [InlineData(".NET-Laufzeit")]
    [InlineData("JetBrains Mono")]
    public void Mitgelieferte_Komponenten_und_Schrift_sind_genannt(string name) => Assert.Contains(name, Hinweise());

    [Fact]
    public void Kein_Roslyn_mehr()
    {
        Assert.DoesNotContain("Microsoft.CodeAnalysis", Hinweise());
        Assert.DoesNotContain("SharpLab", Hinweise());
    }

    [Fact]
    public void Versionen_passen_zum_Einbettungsskript()
    {
        string text = Hinweise();
        Assert.Contains("24.18.0", text);
        Assert.Contains("5.9.3", text);
    }

    [Fact]
    public void Volltexte_der_Lizenzen_sind_enthalten()
    {
        string text = Hinweise();
        Assert.Contains("Permission is hereby granted, free of charge", text);           // MIT
        Assert.Contains("TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION", text); // Apache-2.0
        Assert.DoesNotContain("PYTHON SOFTWARE FOUNDATION LICENSE VERSION 2", text);
        Assert.Contains("SIL OPEN FONT LICENSE Version 1.1", text);                       // OFL
        Assert.True(text.Split("Permission is hereby granted").Length > 2);
    }

    [Fact]
    public void Eigene_MIT_Lizenz_liegt_bei()
    {
        string lic = File.ReadAllText(Path.Combine(Wurzel(), "LICENSE"));
        Assert.StartsWith("MIT License", lic);
        Assert.Contains("Copyright (c) 2026 Willi Gering, Gering Digital", lic);
        Assert.Contains("Permission is hereby granted, free of charge", lic);
        string csproj = File.ReadAllText(Path.Combine(Wurzel(), "src/JSLab/JSLab.csproj"));
        Assert.Contains("<PackageLicenseExpression>MIT</PackageLicenseExpression>", csproj);
        Assert.Contains("JSLab.LICENSE", csproj);
        Assert.Contains("MIT-Lizenz", File.ReadAllText(Path.Combine(Wurzel(), "LIESMICH.txt")));
    }
}
