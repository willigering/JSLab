# Startet die App auf echtem Windows, bedient die Fensteraufteilung und prüft, dass nichts abgeschnitten ist.
param([Parameter(Mandatory)][string]$Exe, [Parameter(Mandatory)][string]$DatenOrdner,
      [string[]]$Pflicht = @('Standard', 'Fokus', 'Programm ausführen'), [string]$Bilder = "$env:TEMP\fenstertest")
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes, System.Drawing, System.Windows.Forms
Add-Type @'
using System; using System.Runtime.InteropServices;
public static class Fenster {
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h, int x, int y, int w, int ht, bool r);
}
'@
New-Item -ItemType Directory -Force $Bilder | Out-Null
$script:n = 1
$datei = Join-Path $DatenOrdner 'layout.json'

function Pruefe($ok, $text) { if ($ok) { Write-Host "OK: $text" } else { Foto 'fehler'; Bilder-Ausgeben; throw "FEHLER: $text" } }
function Foto($name) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bild = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bild); $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $bild.Save((Join-Path $Bilder "$($script:n)-$name.png")); $g.Dispose(); $bild.Dispose(); $script:n++
}
function Bilder-Ausgeben {
  foreach ($d in Get-ChildItem $Bilder -Filter *.png) {
    $q = [System.Drawing.Image]::FromFile($d.FullName)
    $k = New-Object System.Drawing.Bitmap $q, 900, ([int](900 * $q.Height / $q.Width))
    $ms = New-Object System.IO.MemoryStream
    $k.Save($ms, [System.Drawing.Imaging.ImageFormat]::Jpeg)
    Write-Host "BILD:$($d.BaseName):$([Convert]::ToBase64String($ms.ToArray()))"
    $q.Dispose(); $k.Dispose()
  }
}
function Starte {
  $p = Start-Process $Exe -PassThru
  $bis = (Get-Date).AddSeconds(90)
  while ((Get-Date) -lt $bis) { $p.Refresh(); if ($p.MainWindowHandle -ne 0) { break }; Start-Sleep -Milliseconds 500 }
  Pruefe ($p.MainWindowHandle -ne 0) 'App startet'
  Start-Sleep 6
  [void][Fenster]::SetForegroundWindow($p.MainWindowHandle)
  return $p
}
function Wurzel($p) { [System.Windows.Automation.AutomationElement]::FromHandle($p.MainWindowHandle) }
function Knopf($p, $name) {
  $und = New-Object System.Windows.Automation.AndCondition(
    (New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::NameProperty, $name)),
    (New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ControlTypeProperty, [System.Windows.Automation.ControlType]::Button)))
  (Wurzel $p).FindFirst([System.Windows.Automation.TreeScope]::Descendants, $und)
}
function Druecke($p, $name) {
  $k = Knopf $p $name
  Pruefe ($null -ne $k) "Knopf $name vorhanden"
  $k.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
  Start-Sleep -Milliseconds 900
}
function Passt($p, $lage) {
  $f = (Wurzel $p).Current.BoundingRectangle
  foreach ($name in $Pflicht) {
    $k = Knopf $p $name
    if ($null -eq $k -and $name -eq 'Fokus') { $k = Knopf $p 'Fokus beenden' }
    Pruefe ($null -ne $k) "$lage : $name ist da"
    $r = $k.Current.BoundingRectangle
    Pruefe ($r.Width -gt 0 -and $r.Left -ge $f.Left -and $r.Right -le $f.Right + 1 -and $r.Bottom -le $f.Bottom + 1) "$lage : $name vollständig sichtbar"
  }
}
function Zustand { Get-Content $datei -Raw | ConvertFrom-Json }
function Beende($p) { [void]$p.CloseMainWindow(); Pruefe ($p.WaitForExit(20000)) 'App schließt sich' }

$aufloesungen = @()
foreach ($a in @(@(1920, 1080), @(1366, 768), @(1280, 720), @(1024, 768))) {
  try { Set-DisplayResolution -Width $a[0] -Height $a[1] -Force -ErrorAction Stop; Start-Sleep 2 }
  catch { Write-Host "Auflösung $($a[0])x$($a[1]) nicht einstellbar: $_"; continue }
  Remove-Item $datei -ErrorAction SilentlyContinue
  $p = Starte
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  Passt $p "$($b.Width)x$($b.Height)"
  Foto "start-$($b.Width)x$($b.Height)"
  Beende $p
  $aufloesungen += "$($b.Width)x$($b.Height)"
}
Write-Host "Geprüfte Auflösungen: $($aufloesungen -join ', ')"

# Kleines Fenster, wie bei 150 % Skalierung auf 1280x720
Remove-Item $datei -ErrorAction SilentlyContinue
$p = Starte
[void][Fenster]::ShowWindow($p.MainWindowHandle, 9)
Start-Sleep 1
[void][Fenster]::MoveWindow($p.MainWindowHandle, 0, 0, 853, 472, $true)
Start-Sleep 2
Passt $p '853x472'
Foto 'klein'
[void][Fenster]::ShowWindow($p.MainWindowHandle, 3)
Start-Sleep 2

Druecke $p 'Menü'
Pruefe ((Zustand).Verborgen -contains 'nav') 'Menü ausgeblendet und gemerkt'
Druecke $p 'Menü'
Druecke $p 'Ausgabe'
Foto 'ohne-ausgabe'
Pruefe ((Zustand).Verborgen -contains 'ausgabe') 'Ausgabe eingeklappt'
[System.Windows.Forms.SendKeys]::SendWait('{F5}')
Start-Sleep 8
Pruefe (-not ((Zustand).Verborgen -contains 'ausgabe')) 'beim Ausführen öffnet sich die Ausgabe wieder'
Foto 'nach-ausfuehren'
Druecke $p 'Editor'
Foto 'ohne-editor'
Druecke $p 'Editor'
Druecke $p 'Fokus'
Foto 'fokus'
Beende $p

$p = Starte
Pruefe ((Zustand).Fokus -eq $true) 'Aufteilung ist nach dem Neustart noch gespeichert'
Pruefe ($null -ne (Knopf $p 'Fokus beenden')) 'Fokusansicht wird wiederhergestellt'
Foto 'neustart'
Druecke $p 'Standard'
Pruefe ((Zustand).Fokus -eq $false -and (@((Zustand).Verborgen) -join ',') -eq 'liste') 'Standard setzt auf die neue Aufteilung zurück (Lektionsliste ausgeblendet)'
Beende $p
Bilder-Ausgeben
