# JSLab – Der interaktive JavaScript-Trainer

Eigenständiger Ableger von [PythonLab](https://github.com/willigering/PythonLab) für JavaScript.
Windows-App (WPF, .NET 10) mit **mitgeliefertem Node.js** – auf dem Rechner muss nichts installiert sein.

**Version 0.2.0** enthält den kompletten Kurs: 28 Lektionen in 5 Stufen, 224 Übungen, Quiz, Begriffe und 75 freie Aufgaben.

Entwickelt von Willi Gering, Gering Digital. MIT-Lizenz.

## Funktionen

- **Lernpfad** mit 28 Lektionen in 5 Stufen (Grundlagen, Kontrollstrukturen, Daten & Funktionen, Klassen & Objekte, Projekte):
  Theorie-Seite, Quiz, Knopf „Zu den Übungen“ und 8 Übungen pro Lektion
  („Nächste Lektion“ ab 5 gelösten, grün bei 8). Zusätzlich 75 freie Aufgaben in drei Schwierigkeitsgraden.
- **Editor** (AvalonEdit) mit JavaScript-Syntaxfarben, automatischer Einrückung nach `{`,
  **Autovervollständigung über den TypeScript-Sprachdienst** und Codeausschnitten (Kürzel + Tab Tab: `cl`, `for`, `if`, `fun`, `while` …).
- **Ausführen** als eigener Node.js-Prozess; `input()` funktioniert in der Konsole,
  Abbruch/Zeitlimit beendet den Prozess, Fehlermeldungen werden verständlich aufbereitet.
- **KI-Hilfe** (gestufte Hinweise, dann Lösung; Zeilenmarkierung; Erklären/Fragen) – sprachbewusst (`language: "javascript"`).
- Matrix-Regen mit JavaScript-Zeichen in Gelb und Anthrazit. Die Zeichen fallen nicht, sie erscheinen an ihrem Platz und blenden aus. Logo: „JS“-Kachel.

## Aufbau

| Ordner | Inhalt |
|---|---|
| `src/JSLab` | WPF-Oberfläche |
| `src/JSLab.Engine` | Logik ohne UI: Node-Umgebung, Ausführung, Prüfer, TypeScript-Dienst, Lektionen, KI-Anfragen |
| `src/JSLab.Engine/Node` | `ausfuehren.js` (Runner), `ts_dienst.js` (Autovervollständigung) – eingebettet |
| `tests/JSLab.Tests` | xUnit-Tests |
| `werkzeuge/node-einbetten.sh` | baut `node-laufzeit/` (Node.js-Windows-Zip + TypeScript) |
| `werkzeuge/js-kurs/` | Kursgenerator → `Lektionen.json` |
| `werkzeuge/logo/` | Logo und `app.ico` |
| `installer/` | Portable ZIP und NSIS-Installer |

Die Server-Seite der KI-Hilfe und des Feedbacks liegt im Repo der Website (`sharplab/ki.php`, `sharplab/feedback.php` in `willigering/gering-digital`). JSLab meldet sich dort mit `language:"javascript"` und `app:"JSLab"`.

## Bauen

```bash
bash werkzeuge/node-einbetten.sh              # einmalig: node-laufzeit/ anlegen
dotnet build src/JSLab/JSLab.csproj -c Release -p:EnableWindowsTargeting=true
bash installer/release-bauen.sh release       # JSLab-Windows.zip + JSLab-Setup.exe
```

Tests brauchen Node.js und TypeScript. Liegt `node` im PATH und `node_modules/typescript` im Projekt, reicht:

```bash
npm install --no-save typescript@5.9.3
dotnet test tests/JSLab.Tests/JSLab.Tests.csproj
```

Ein anderes Node.js setzt du mit `JSLAB_NODE` (Pfad zur `node.exe`).

## Lizenz

MIT – © 2026 Willi Gering, Gering Digital. Komponenten Dritter (Node.js, TypeScript, AvalonEdit,
JetBrains Mono, .NET): siehe [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt).
