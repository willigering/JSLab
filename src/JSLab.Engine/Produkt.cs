namespace JSLab.Engine;

/// <summary>
/// Name, Sprache, Repo und Server-Adressen von JSLab an einer Stelle.
/// </summary>
public static class Produkt
{
    /// <summary>Name der App (Fenstertitel, Feedback-Betreff, Update-Dateinamen).</summary>
    public const string Name = "JSLab";
    public const string Untertitel = "Der interaktive JavaScript-Trainer";
    public const string Sprache = "JavaScript";
    /// <summary>Kennung der Sprache für den Server (KI-Hilfe: Prompt für JavaScript, ohne C# oder Python zu verändern).</summary>
    public const string SprachKennung = "javascript";
    /// <summary>Text in der Logo-Kachel.</summary>
    public const string Kuerzel = "JS";
    public const string Entwickler = "Willi Gering, Gering Digital";

    /// <summary>Lokaler Datenordner unter %AppData% – getrennt von SharpLab („CSharpLernen“), damit sich nichts vermischt.</summary>
    public const string DatenOrdner = "JSLab";
    /// <summary>Unterordner im selbst gewählten Speicherort (z. B. OneDrive\JSLab) – SharpLab benutzt „SharpLab“.</summary>
    public const string SyncUnterordner = "JSLab";

    // ---- Auto-Update (öffentliches Repo willigering/JSLab; /releases/latest ignoriert Vorabversionen) ----
    public const string GitHubRepo = "willigering/JSLab";
    public const string UpdateZip = Name + "-Windows.zip";
    public const string ExeName = Name + ".exe";
    public const string UninstallSchluessel = @"Software\Microsoft\Windows\CurrentVersion\Uninstall\" + Name;

    // ---- Server (gemeinsam mit SharpLab; das Feld „app“ bzw. „language“ unterscheidet die Apps) ----
    public const string FeedbackEndpunkt = "https://geringdigital.de/sharplab/feedback.php";
    public const string KiEndpunkt = "https://geringdigital.de/sharplab/ki.php";
    /// <summary>Header, den die Server-Skripte als Client-Kennung erwarten (gleich wie bei SharpLab).</summary>
    public const string ClientHeader = "X-SharpLab-Client";
}
