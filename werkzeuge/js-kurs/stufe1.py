# Stufe 1 – Grundlagen (l01–l06), JavaScript
from baukasten import A, Q, R, OHNE, c, lektion, begriff

LESSONS = []
GLOSSARY = []

RECHNEN = [R(r"365\s*\*\s*24|24\s*\*\s*365", "Lass das Programm die Zahl ausrechnen, statt sie selbst einzutippen.")]

LESSONS.append(lektion(
    "l01", "Dein erstes Programm", 1,
    "Jedes Programm fängt klein an: Du lässt den Computer Text ausgeben.",
    """
## Text ausgeben
Mit `console.log("...")` schreibst du eine Zeile in die Konsole.

- Der Text steht in Anführungszeichen: `"Hallo"` oder `'Hallo'`. So einen Text nennt man **String**.
- Jeder Aufruf schreibt eine eigene Zeile. `console.log()` macht eine Leerzeile.
- Mehrere Werte, getrennt durch Kommas, bekommen automatisch ein Leerzeichen: `console.log("Ich bin", 31, "Jahre alt.")`

## Rechnen
`+` plus, `-` minus, `*` mal, `/` geteilt. Steht eine Rechnung **ohne** Anführungszeichen in `console.log`, erscheint das Ergebnis: `console.log(7 * 6)` zeigt `42`.

## Kommentare
Alles hinter `//` ist ein Kommentar. JavaScript ignoriert ihn.

## Groß- und Kleinschreibung
`console` ist richtig. Ein großer Anfangsbuchstabe ist ein anderer Name.
""",
    '// Mein erstes Programm\nconsole.log("Hallo, Welt!")\nconsole.log("Ich lerne JavaScript.")\nconsole.log()\nconsole.log("Ein Tag hat", 24, "Stunden.")\nconsole.log(7 * 6)\n',
    "Klick auf Ausführen oder drück F5. Änder den Text ruhig und probier es nochmal.",
    [
        Q("Welche Zeile gibt Hallo aus?", ['console.log("Hallo")', 'Console.log("Hallo")', 'console.log Hallo', 'echo("Hallo")'], 0,
          "console wird kleingeschrieben, der Text steht in Klammern und Anführungszeichen."),
        Q("Was gibt console.log(2 + 3) aus?", ["2 + 3", "5", "23", "Einen Fehler"], 1,
          "Ohne Anführungszeichen wird gerechnet. Das Ergebnis ist 5."),
        Q("Wozu dient // ?", ["Es beendet einen Befehl", "Es startet einen Kommentar", "Es gibt eine Zahl aus", "Es macht eine Leerzeile"], 1,
          "Alles hinter // ist eine Notiz und wird ignoriert."),
    ],
    [
        A("Hallo, Welt!", "Schreib ein Programm, das diesen Gruß ausgibt:", 'console.log("Hallo, Welt!")\n',
          "Schau dir das Beispiel in der Theorie an. Der Text soll genauso in der Konsole stehen.",
          alt=["console.log('Hallo, Welt!')\n"], falsch=['console.log("Guten Tag")\n']),
        A("Zwei Zeilen", "Gib genau diese zwei Zeilen aus:", 'console.log("Ich lerne JavaScript.")\nconsole.log("Das macht Spaß!")\n',
          "Jede Zeile der Ausgabe braucht einen eigenen Aufruf.",
          falsch=['console.log("Ich lerne Python.")\n']),
        A("Steckbrief", "Gib diesen Steckbrief aus:", 'console.log("Name: Lena")\nconsole.log("Alter: 31")\nconsole.log("Hobby: Gitarre")\n',
          "Drei Zeilen. Achte auf den Doppelpunkt und das Leerzeichen dahinter.",
          alt=['console.log("Name:", "Lena")\nconsole.log("Alter:", 31)\nconsole.log("Hobby:", "Gitarre")\n'],
          falsch=['console.log("Name:Lena")\n']),
        A("Mit Abstand", "Gib diese drei Zeilen aus. Die mittlere Zeile ist leer:", 'console.log("Oben")\nconsole.log()\nconsole.log("Unten")\n',
          "Auch eine leere Zeile ist eine Zeile. In der Theorie steht, wie sie entsteht.",
          alt=['console.log("Oben")\nconsole.log("")\nconsole.log("Unten")\n'],
          falsch=['console.log("Links")\nconsole.log("Rechts")\n']),
        A("Ein Zitat", "Gib diesen Satz genau so aus, mit den Anführungszeichen:", 'console.log(\'Sie sagte: "JavaScript ist super!"\')\n',
          "Ein Text kann mit \" oder mit ' beginnen. Was tust du, wenn das eine Zeichen im Text vorkommt?",
          alt=['console.log("Sie sagte: \\"JavaScript ist super!\\"")\n'],
          falsch=['console.log("Sie schwieg.")\n']),
        A("Sternen-Dreieck", "Gib ein Dreieck aus Sternen aus. Zeile 1 hat einen Stern, Zeile 2 zwei, Zeile 3 drei und Zeile 4 vier.",
          'console.log("*")\nconsole.log("**")\nconsole.log("***")\nconsole.log("****")\n',
          "Pro Zeile ein Aufruf. Zähl die Sterne nach.",
          falsch=['console.log("****")\n']),
        A("Stunden im Jahr", "Ein Tag hat 24 Stunden. Gib aus, wie viele Stunden ein Jahr mit 365 Tagen hat. Die Zahl soll dein Programm selbst ausrechnen.",
          "console.log(365 * 24)\n", "Was steht in den Klammern, wenn nicht der Text, sondern das Ergebnis erscheinen soll?",
          req=RECHNEN, anzeige=None, alt=["console.log(24 * 365)\n"], falsch=["console.log(365 * 12)\n", "console.log(24)\n"]),
        A("Ein ganzer Satz", "Gib diesen Satz aus. Die Zahl soll dein Programm selbst aus 365 Tagen mit je 24 Stunden ausrechnen:",
          'console.log("Ein Jahr hat", 365 * 24, "Stunden.")\n',
          "Du kannst mehrere Werte nacheinander ausgeben. In der Theorie steht, wie sie getrennt werden.",
          req=RECHNEN,
          alt=['console.log("Ein Jahr hat " + (365 * 24) + " Stunden.")\n', 'console.log(`Ein Jahr hat ${365 * 24} Stunden.`)\n'],
          falsch=['console.log("Ein Jahr hat", 365, "Stunden.")\n']),
    ]))

GLOSSARY += [
    begriff("console.log", "Schreibt Werte in die Konsole. Jeder Aufruf endet mit einer neuen Zeile.", 'console.log("Hallo")'),
    begriff("String", "Ein Text. Er steht in Anführungszeichen, \" oder '.", '"Hallo, Welt!"'),
    begriff("Kommentar", "Notiz hinter //. JavaScript ignoriert sie.", "// Notiz"),
    begriff("Konsole", "Das Textfenster, in dem die Ausgaben deines Programms erscheinen."),
    begriff("Funktion", "Ein Befehl mit Namen, den man mit runden Klammern aufruft.", "console.log()"),
    begriff("Argument", "Ein Wert in den Klammern. Mehrere Argumente trennt ein Komma.", 'console.log("Alter:", 31)'),
]

LESSONS.append(lektion(
    "l02", "Variablen und Datentypen", 1,
    "Variablen sind beschriftete Kisten. Du legst einen Wert hinein und holst ihn später über den Namen wieder heraus.",
    """
## Anlegen
```
const name = "Lena"
let alter = 31
let dabei = true
```
`const` bleibt, wie es ist. `let` darf später einen neuen Wert bekommen. Das `=` bedeutet **speichern**, nicht „ist gleich“.

## Typen
- Text in Anführungszeichen: `"Lena"`
- Zahl ohne Anführungszeichen: `31`, `3.5`
- Wahrheitswert: `true` oder `false`

## Neuer Wert
```
let punkte = 10
punkte = punkte + 5
console.log(punkte)
```
Rechts wird zuerst gerechnet, dann landet 15 in `punkte`.

Namen bestehen aus Buchstaben, Ziffern und `_`. Sie fangen nicht mit einer Ziffer an. Groß- und Kleinschreibung zählt: `alter` und `Alter` sind zwei Namen.
""",
    'const name = "Lena"\nlet alter = 31\nlet dabei = true\nconsole.log(name)\nconsole.log(alter)\nalter = alter + 1\nconsole.log(alter)\nconsole.log(dabei)\n',
    "const für Werte, die bleiben. let, wenn sich der Wert ändert.",
    [
        Q("Was bedeutet das Zeichen = hier?", ["ist gleich", "speichere den Wert rechts im Namen links", "plus", "vergleiche"], 1,
          "Rechts steht der Wert, links der Name, unter dem du ihn wiederfindest."),
        Q("Welcher Name ist erlaubt?", ["2alter", "alter", "alter-jahre", "let"], 1,
          "Ein Name fängt mit einem Buchstaben an. let ist ein reserviertes Wort."),
        Q("Womit legst du einen Wert an, der sich später ändern darf?", ["const", "let", "console.log", "true"], 1,
          "let darf einen neuen Wert bekommen. const nicht."),
    ],
    [
        A("Name ausgeben", "Das Programm merkt sich den Namen Lena und gibt ihn aus.",
          'const name = "Lena"\nconsole.log(name)\n',
          "Erst speichern, dann den Namen in die Ausgabe geben, ohne Anführungszeichen.",
          alt=['let name = "Lena"\nconsole.log(name)\n'], falsch=['console.log("name")\n']),
        A("Zwei Angaben", "Speichere den Namen Tom und das Alter 12. Gib beides aus, jede Angabe in einer eigenen Zeile.",
          'const name = "Tom"\nconst alter = 12\nconsole.log(name)\nconsole.log(alter)\n',
          "Text in Anführungszeichen, die Zahl ohne.",
          falsch=['console.log("Tom")\nconsole.log("zwölf")\n']),
        A("Nachzählen", "Starte bei 0 Punkten. Addiere 5 und gib den neuen Stand aus. Addiere noch einmal 3 und gib den Stand wieder aus.",
          'let punkte = 0\npunkte = punkte + 5\nconsole.log(punkte)\npunkte = punkte + 3\nconsole.log(punkte)\n',
          "Der neue Wert entsteht aus dem alten. Gib nach jedem Schritt aus.",
          alt=['let punkte = 0\nconsole.log(punkte + 5)\nconsole.log(punkte + 5 + 3)\n'],
          falsch=['console.log(5)\nconsole.log(3)\n']),
        A("Wahr oder falsch", "Speichere, dass die Lampe an ist (wahr). Gib diesen Wert aus. Danach ist die Lampe aus. Gib den neuen Wert aus.",
          'let an = true\nconsole.log(an)\nan = false\nconsole.log(an)\n',
          "Die beiden Wahrheitswerte heißen true und false, ohne Anführungszeichen.",
          falsch=['console.log("an")\nconsole.log("aus")\n']),
        A("Begrüßung aus dem Speicher", "Speichere den Namen Mira. Gib eine Zeile aus: Hallo Mira. Der Name kommt aus dem Speicher, nicht als fest eingetippter Satz.",
          'const name = "Mira"\nconsole.log("Hallo", name)\n',
          "Text und Name sind zwei Werte hintereinander.",
          alt=['const name = "Mira"\nconsole.log("Hallo " + name)\n'],
          falsch=['console.log("Hallo Tom")\n']),
        A("Preis mal Menge", "Ein Apfel kostet 2 Euro. Es werden 4 Stück genommen. Speichere Preis und Menge und gib den Gesamtpreis aus.",
          'const preis = 2\nconst menge = 4\nconsole.log(preis * menge)\n',
          "Die beiden Zahlen speichern, dann miteinander malnehmen.",
          req=[OHNE("8")], alt=['const preis = 2\nconst menge = 4\nconsole.log(menge * preis)\n'],
          falsch=['console.log(2 + 4)\n']),
        A("Verdoppeln", "Speichere die Zahl 7. Gib sie aus, verdopple sie, gib das Ergebnis aus.",
          'let zahl = 7\nconsole.log(zahl)\nzahl = zahl * 2\nconsole.log(zahl)\n',
          "Erst der alte Wert, dann der neue.",
          falsch=['console.log(7)\nconsole.log(7)\n']),
        A("Stadt und Land", "Speichere die Stadt Köln und das Land Deutschland. Gib eine Zeile aus: Köln liegt in Deutschland.",
          'const stadt = "Köln"\nconst land = "Deutschland"\nconsole.log(stadt, "liegt in", land)\n',
          "Drei Werte in einer Zeile: Stadt, ein fester Text, Land.",
          alt=['const stadt = "Köln"\nconst land = "Deutschland"\nconsole.log(stadt + " liegt in " + land)\n'],
          falsch=['console.log("Köln liegt in Frankreich")\n']),
    ]))

GLOSSARY += [
    begriff("Variable", "Ein Name für einen Wert. Über den Namen holst du den Wert wieder hervor.", 'const name = "Lena"'),
    begriff("const", "Legt einen Namen an, dessen Wert bleiben soll.", 'const stadt = "Köln"'),
    begriff("let", "Legt einen Namen an, dessen Wert sich später ändern darf.", "let punkte = 0"),
    begriff("Zahl", "Ein Wert ohne Anführungszeichen, zum Beispiel 31 oder 3.5.", "let alter = 31"),
    begriff("true und false", "Die beiden Wahrheitswerte. true heißt ja, false heißt nein.", "let an = true"),
    begriff("Zuweisung", "Das Speichern eines Werts mit =.", "punkte = punkte + 5"),
]

LESSONS.append(lektion(
    "l03", "Rechnen und Operatoren", 1,
    "Der Computer rechnet zuverlässig, wenn du ihm die Rechnung hinschreibst.",
    """
## Die Zeichen
- `+` `-` `*` `/`
- `Math.floor(a / b)` teilt und schneidet den Rest ab: `Math.floor(7 / 2)` ist `3`
- `%` ist der Rest: `7 % 2` ist `1`
- `**` ist die Potenz: `2 ** 3` ist `8`

Punkt und Strich gelten: `*` und `/` vor `+` und `-`. Klammern rechnen zuerst.

Eine Division wie `7 / 2` ergibt `3.5`, mit einem Punkt, nicht mit einem Komma.
""",
    'console.log(7 + 3)\nconsole.log(7 - 3)\nconsole.log(7 * 3)\nconsole.log(7 / 2)\nconsole.log(Math.floor(7 / 2))\nconsole.log(7 % 2)\nconsole.log(2 ** 3)\n',
    "Teilung ohne Rest macht Math.floor. Der Rest allein ist %.",
    [
        Q("Was ist 7 % 2?", ["3.5", "3", "1", "14"], 2, "Der Rest beim Teilen von 7 durch 2 ist 1."),
        Q("Was ist Math.floor(7 / 2)?", ["3.5", "3", "4", "1"], 1, "Math.floor schneidet den Nachkommateil ab."),
        Q("Was ist 2 ** 4?", ["6", "8", "16", "24"], 2, "2 hoch 4 ist 16."),
    ],
    [
        A("Summe", "Gib die Summe aus 40 und 2 aus. Das Programm rechnet selbst.",
          "console.log(40 + 2)\n", "Plus schreibt man mit +.",
          req=[OHNE("42")], falsch=['console.log(40)\n']),
        A("Rest", "7 Bonbons werden auf 3 Kinder verteilt, jedes bekommt gleich viele ganze Bonbons. Gib aus, wie viele übrig bleiben.",
          "console.log(7 % 3)\n", "Der Rest einer Teilung hat ein eigenes Zeichen.",
          req=[OHNE("1")], falsch=["console.log(7 / 3)\n"]),
        A("Ganze Stücke", "17 Stücke werden auf 5 Teller verteilt, nur ganze Stücke. Gib aus, wie viele Stücke jeder Teller bekommt.",
          "console.log(Math.floor(17 / 5))\n", "Die Teilung ohne Rest schneidet ab, was nicht aufgeht.",
          req=[OHNE("3")], falsch=["console.log(17 / 5)\n"]),
        A("Potenz", "Gib 3 hoch 4 aus. Das Programm rechnet die Potenz selbst.",
          "console.log(3 ** 4)\n", "Für hoch gibt es ein eigenes Zeichen aus zwei Sternen.",
          req=[OHNE("81")], falsch=["console.log(3 * 4)\n"]),
        A("Klammern", "Gib das Ergebnis von 2 plus 3, und das mal 4, aus. Die Summe wird zuerst gebildet.",
          "console.log((2 + 3) * 4)\n", "Was in Klammern steht, wird zuerst gerechnet.",
          req=[OHNE("20")], alt=["console.log(4 * (2 + 3))\n"], falsch=["console.log(2 + 3 * 4)\n"]),
        A("Minuten", "3 Stunden haben je 60 Minuten. Gib die Minutenzahl aus. Das Programm rechnet selbst.",
          "console.log(3 * 60)\n", "Stunden mal Minuten pro Stunde.",
          req=[OHNE("180")], falsch=["console.log(3)\n"]),
        A("Beide Ergebnisse", "Teile 20 durch 6. Gib zuerst das abgeschnittene ganzzahlige Ergebnis aus, darunter den Rest.",
          "console.log(Math.floor(20 / 6))\nconsole.log(20 % 6)\n", "Zwei Zeilen: einmal ohne Rest, einmal nur der Rest.",
          falsch=["console.log(20 / 6)\n"]),
        A("Gemischt", "Ein Heft kostet 3 Euro, ein Stift 2 Euro. Es werden 4 Hefte und 5 Stifte gekauft. Gib den Gesamtpreis aus.",
          "console.log(4 * 3 + 5 * 2)\n", "Erst die beiden Produkte, dann die Summe. Oder setze Klammern, wenn dir das klarer ist.",
          req=[OHNE("22")], alt=["console.log((4 * 3) + (5 * 2))\n"], falsch=["console.log(4 + 3 + 5 + 2)\n"]),
    ]))

GLOSSARY += [
    begriff("Operator", "Ein Rechenzeichen wie + - * / %.", "7 % 2"),
    begriff("Math.floor", "Schneidet die Nachkommastellen einer Zahl ab.", "Math.floor(7 / 2)"),
    begriff("Rest", "Was bei einer Teilung übrig bleibt. Das Zeichen dafür ist %.", "7 % 2"),
]

LESSONS.append(lektion(
    "l04", "Eingaben", 1,
    "Programme werden nützlich, wenn sie dich etwas fragen.",
    """
## Fragen
`input("Wie heißt du? ")` zeigt die Frage und wartet auf eine Zeile. Das Ergebnis ist **immer Text**.

## Zur Zahl machen
Zum Rechnen brauchst du `Number(...)`:
```
const alter = Number(input("Alter: "))
console.log(alter + 1)
```
Ohne `Number` würde aus `"12"` und `1` der Text `"121"`, weil Text plus Zahl Text aneinanderhängt.

Die Frage selbst darf anders lauten. Geprüft wird, was dein Programm danach ausgibt.
""",
    'const name = input("Wie heißt du? ")\nconst alter = Number(input("Alter: "))\nconsole.log("Hallo", name)\nconsole.log(alter + 1)\n',
    "input liefert Text. Number macht eine Zahl daraus.",
    [
        Q("Was liefert input()?", ["immer eine Zahl", "immer Text", "immer true", "nichts"], 1,
          "Jede Eingabe kommt als Text an, auch wenn du Ziffern tippst."),
        Q("Womit wird aus dem Text eine Zahl?", ["Number", "console.log", "const", "let"], 0,
          "Number(\"12\") ergibt die Zahl 12."),
        Q("Was ergibt \"3\" + 1, wenn die 3 Text ist?", ["4", "31", "3", "einen Fehler"], 1,
          "Text plus etwas anderes hängt aneinander: \"31\"."),
    ],
    [
        A("Begrüßung", "Das Programm liest einen Namen ein und begrüßt ihn: Hallo und dann der Name.",
          'const name = input("Name: ")\nconsole.log("Hallo", name)\n',
          "Die Eingabe landet in einem Namen. Danach kommt die Begrüßung.",
          ein=[["Lena"], ["Tom"]],
          alt=['const name = input()\nconsole.log("Hallo " + name)\n'],
          falsch=['console.log("Hallo")\n']),
        A("Ein Jahr älter", "Das Programm liest ein Alter ein und gibt das Alter im nächsten Jahr aus, nur die Zahl.",
          'const alter = Number(input("Alter: "))\nconsole.log(alter + 1)\n',
          "Die Eingabe ist Text. Zum Rechnen wird sie zuerst eine Zahl.",
          ein=[["31"], ["8"], ["0"]],
          falsch=['const alter = input("Alter: ")\nconsole.log(alter + 1)\n']),
        A("Doppeltes", "Das Programm liest eine Zahl ein und gibt das Doppelte aus.",
          'const zahl = Number(input("Zahl: "))\nconsole.log(zahl * 2)\n',
          "Erst zur Zahl machen, dann mal zwei.",
          ein=[["6"], ["15"]],
          falsch=['const zahl = Number(input())\nconsole.log(zahl + 2)\n']),
        A("Summe zweier Zahlen", "Das Programm liest zwei Zahlen ein, jede in einer eigenen Zeile, und gibt ihre Summe aus.",
          'const a = Number(input("Erste Zahl: "))\nconst b = Number(input("Zweite Zahl: "))\nconsole.log(a + b)\n',
          "Zwei Fragen, zwei Namen, dann plus.",
          ein=[["3", "4"], ["10", "0"], ["8", "7"]],
          falsch=['const a = Number(input())\nconst b = Number(input())\nconsole.log(a * b)\n']),
        A("Rechteck", "Das Programm liest Breite und Höhe ein und gibt die Fläche aus (Breite mal Höhe).",
          'const breite = Number(input("Breite: "))\nconst hoehe = Number(input("Höhe: "))\nconsole.log(breite * hoehe)\n',
          "Beide Eingaben werden Zahlen, dann multipliziert.",
          ein=[["4", "5"], ["3", "3"]],
          falsch=['const breite = Number(input())\nconst hoehe = Number(input())\nconsole.log(breite + hoehe)\n']),
        A("Vollständiger Name", "Das Programm liest Vorname und Nachname ein und gibt sie in einer Zeile aus, mit einem Leerzeichen dazwischen.",
          'const vor = input("Vorname: ")\nconst nach = input("Nachname: ")\nconsole.log(vor, nach)\n',
          "Beide bleiben Text. Zwei Werte in einer Ausgabe ergeben das Leerzeichen.",
          ein=[["Lena", "Berg"], ["Max", "Mustermann"]],
          alt=['const vor = input()\nconst nach = input()\nconsole.log(vor + " " + nach)\n'],
          falsch=['const vor = input()\nconsole.log(vor)\n']),
        A("Euro in Cent", "Das Programm liest einen Betrag in Euro ein (eine ganze Zahl) und gibt die Cent aus. 1 Euro sind 100 Cent.",
          'const euro = Number(input("Euro: "))\nconsole.log(euro * 100)\n',
          "Die Eingabe wird eine Zahl und mit 100 malgenommen.",
          ein=[["2"], ["15"]], req=[OHNE("200")],
          falsch=['const euro = Number(input())\nconsole.log(euro)\n']),
        A("In fünf Jahren", "Das Programm liest einen Namen und ein Alter ein. Es gibt aus: Name ist in fünf Jahren X.",
          'const name = input("Name: ")\nconst alter = Number(input("Alter: "))\nconsole.log(name, "ist in fünf Jahren", alter + 5)\n',
          "Der Name bleibt Text, das Alter wird eine Zahl, dann kommen 5 dazu.",
          ein=[["Lena", "20"], ["Tim", "7"]],
          alt=['const name = input()\nconst alter = Number(input())\nconsole.log(name + " ist in fünf Jahren " + (alter + 5))\n'],
          falsch=['const name = input()\nconst alter = Number(input())\nconsole.log(name, alter)\n']),
    ],
    beispiel_eingabe=["Lena", "31"]))

GLOSSARY += [
    begriff("input", "Liest eine Zeile von der Tastatur. Das Ergebnis ist immer Text.", 'input("Name: ")'),
    begriff("Number", "Macht aus einem Text eine Zahl.", 'Number("12")'),
]

LESSONS.append(lektion(
    "l05", "Template-Strings", 1,
    "Sätze mit eingesetzten Werten schreibt man in JavaScript besonders lesbar.",
    """
## Backticks
Ein Template-String steht in schrägen Anführungszeichen, den Backticks:
```
const name = "Lena"
const alter = 31
console.log(`Hallo ${name}, du bist ${alter}.`)
```
`${...}` setzt das Ergebnis an diese Stelle. Innen darf gerechnet werden: `${alter + 1}`.

Mehrzeilige Texte dürfen die Zeilen wirklich umbrechen, zwischen den Backticks.
""",
    'const name = "Lena"\nconst alter = 31\nconsole.log(`Hallo ${name}, du bist ${alter}.`)\nconsole.log(`Nächstes Jahr: ${alter + 1}`)\n',
    "Backticks außen, ${ } um den eingesetzten Wert.",
    [
        Q("Worin steht ein Template-String?", ["normale Anführungszeichen", "Backticks", "Klammern", "Kommentare"], 1,
          "Die schrägen Zeichen ` öffnen und schließen ihn."),
        Q("Was setzt einen Wert in den Text ein?", ["${ }", "#", "//", "++"], 0,
          "Zwischen ${ und } steht der Name oder die Rechnung."),
        Q("Was ergibt `2 + 2 = ${2 + 2}`?", ["2 + 2 = 2 + 2", "2 + 2 = 4", "4", "einen Fehler"], 1,
          "Der Text bleibt stehen, in den Klammern wird gerechnet."),
    ],
    [
        A("Hallo mit Name", "Speichere den Namen Nora. Gib genau diese Zeile aus: Hallo Nora! Der Name kommt aus dem Speicher.",
          'const name = "Nora"\nconsole.log(`Hallo ${name}!`)\n',
          "Der feste Text und der eingesetzte Name stehen in einem gemeinsamen Text mit Backticks.",
          alt=['const name = "Nora"\nconsole.log("Hallo " + name + "!")\n'],
          falsch=['console.log("Hallo Mia!")\n']),
        A("Alterssatz", "Speichere das Alter 9. Gib aus: Du bist 9 Jahre alt.",
          'const alter = 9\nconsole.log(`Du bist ${alter} Jahre alt.`)\n',
          "Die Zahl wird an der passenden Stelle eingesetzt.",
          alt=['const alter = 9\nconsole.log("Du bist " + alter + " Jahre alt.")\n'],
          falsch=['console.log("Du bist neun Jahre alt.")\n']),
        A("Nächstes Jahr", "Das Programm liest ein Alter ein und gibt aus: In einem Jahr bist du X.",
          'const alter = Number(input("Alter: "))\nconsole.log(`In einem Jahr bist du ${alter + 1}.`)\n',
          "Erst zur Zahl machen, dann im Satz um 1 erhöhen.",
          ein=[["14"], ["40"]],
          falsch=['const alter = Number(input())\nconsole.log(`In einem Jahr bist du ${alter}.`)\n']),
        A("Produkt", "Speichere Artikel Heft und Preis 3. Gib aus: Heft kostet 3 Euro.",
          'const artikel = "Heft"\nconst preis = 3\nconsole.log(`${artikel} kostet ${preis} Euro.`)\n',
          "Zwei Stellen im Satz, zwei Namen.",
          alt=['const artikel = "Heft"\nconst preis = 3\nconsole.log(artikel + " kostet " + preis + " Euro.")\n'],
          falsch=['console.log("Stift kostet 9 Euro.")\n']),
        A("Fläche im Satz", "Das Programm liest Breite und Höhe ein und gibt aus: Die Fläche ist X.",
          'const breite = Number(input("Breite: "))\nconst hoehe = Number(input("Höhe: "))\nconsole.log(`Die Fläche ist ${breite * hoehe}.`)\n',
          "Die Rechnung darf direkt in den geschweiften Klammern stehen.",
          ein=[["6", "7"], ["2", "2"]],
          falsch=['const breite = Number(input())\nconst hoehe = Number(input())\nconsole.log(`Die Fläche ist ${breite + hoehe}.`)\n']),
        A("Zwei Zeilen", "Speichere den Namen Ali. Gib zwei Zeilen aus: erste Zeile Hallo Ali, zweite Zeile Willkommen.",
          'const name = "Ali"\nconsole.log(`Hallo ${name}`)\nconsole.log("Willkommen")\n',
          "Zwei Ausgaben. Nur die erste braucht den Namen.",
          falsch=['console.log("Hallo")\nconsole.log("Willkommen")\n']),
        A("Punktestand", "Speichere 10 Punkte. Gib aus: Stand: 10. Addiere 5 und gib aus: Stand: 15.",
          'let punkte = 10\nconsole.log(`Stand: ${punkte}`)\npunkte = punkte + 5\nconsole.log(`Stand: ${punkte}`)\n',
          "Dieselbe Satzform, dazwischen der neue Wert.",
          req=[OHNE("15")],
          falsch=['console.log("Stand: 10")\nconsole.log("Stand: 10")\n']),
        A("Rechnung zeigen", "Das Programm liest zwei Zahlen ein und gibt eine Zeile aus wie: 2 + 5 = 7. Die Zahlen und die Summe kommen aus der Rechnung, nicht als fest getippter Satz.",
          'const a = Number(input("a: "))\nconst b = Number(input("b: "))\nconsole.log(`${a} + ${b} = ${a + b}`)\n',
          "Dreimal wird etwas eingesetzt: die erste Zahl, die zweite und die Summe.",
          ein=[["2", "5"], ["10", "10"]],
          falsch=['const a = Number(input())\nconst b = Number(input())\nconsole.log(a + b)\n']),
    ]))

GLOSSARY += [
    begriff("Template-String", "Ein Text in Backticks, in den Werte mit ${ } eingesetzt werden.", '`Hallo ${name}`'),
]

LESSONS.append(lektion(
    "l06", "Texte bearbeiten", 1,
    "Texte kann man nicht nur ausgeben, sondern auch untersuchen und umbauen.",
    """
## Länge und Stücke
- `text.length` ist die Anzahl der Zeichen.
- `text[0]` ist das erste Zeichen. Die Zählung beginnt bei 0.
- `text.slice(1, 4)` nimmt die Zeichen ab Position 1 bis vor 4.
- `text.toUpperCase()` macht Großbuchstaben, `text.toLowerCase()` Kleinbuchstaben.
- `text.includes("ab")` ist true, wenn `ab` vorkommt.
- `"ha".repeat(3)` ergibt `hahaha`.
- `"a" + "b"` hängt Texte aneinander.

Diese Schritte verändern den ursprünglichen Text nicht. Sie liefern einen neuen.
""",
    'const wort = "JavaScript"\nconsole.log(wort.length)\nconsole.log(wort[0])\nconsole.log(wort.toUpperCase())\nconsole.log(wort.slice(0, 4))\nconsole.log(wort.includes("Script"))\nconsole.log("ha".repeat(3))\n',
    "length, [0], slice, toUpperCase, includes und repeat.",
    [
        Q("Welches Zeichen hat den Index 0?", ["das letzte", "das erste", "das zweite", "keins"], 1,
          "Die Zählung beginnt bei 0."),
        Q("Was ergibt \"ab\".repeat(2)?", ["ab", "abab", "ab2", "aabb"], 1,
          "repeat hängt den Text so oft aneinander, wie die Zahl sagt."),
        Q("Verändert toUpperCase() den gespeicherten Text?", ["ja, immer", "nein, es entsteht ein neuer Text", "nur bei const", "nur bei Zahlen"], 1,
          "Du bekommst einen neuen Text. Der alte bleibt, solange du ihn nicht neu speicherst."),
    ],
    [
        A("Länge", "Das Programm liest ein Wort ein und gibt nur die Anzahl der Zeichen aus.",
          'const wort = input("Wort: ")\nconsole.log(wort.length)\n',
          "Jeder Text kennt seine Länge.",
          ein=[["Haus"], ["Ei"], ["Fahrrad"]],
          alt=['const wort = input("Wort: ")\nlet n = 0\nfor (const c of wort) n = n + 1\nconsole.log(n)\n'],
          falsch=['const wort = input()\nconsole.log(wort)\n']),
        A("Erster Buchstabe", "Das Programm liest ein Wort ein und gibt nur das erste Zeichen aus.",
          'const wort = input("Wort: ")\nconsole.log(wort[0])\n',
          "Das erste Zeichen hat die Position 0.",
          ein=[["Lena"], ["Zoo"]],
          alt=['const wort = input("Wort: ")\nconsole.log(wort.slice(0, 1))\n'],
          falsch=['const wort = input()\nconsole.log(wort)\n']),
        A("Groß", "Das Programm liest ein Wort ein und gibt es in Großbuchstaben aus.",
          'const wort = input("Wort: ")\nconsole.log(wort.toUpperCase())\n',
          "Es gibt einen Schritt, der aus einem Text Großbuchstaben macht.",
          ein=[["hallo"], ["Köln"]],
          falsch=['const wort = input()\nconsole.log("anders")\n']),
        A("Klein", "Das Programm liest ein Wort ein und gibt es in Kleinbuchstaben aus.",
          'const wort = input("Wort: ")\nconsole.log(wort.toLowerCase())\n',
          "Der Gegenschritt zu den Großbuchstaben.",
          ein=[["HALLO"], ["JavaScript"]],
          falsch=['const wort = input()\nconsole.log("ANDERS")\n']),
        A("Die ersten drei", "Das Programm liest ein Wort mit mindestens drei Zeichen ein und gibt nur die ersten drei Zeichen aus.",
          'const wort = input("Wort: ")\nconsole.log(wort.slice(0, 3))\n',
          "slice nimmt ein Stück. Der Start zählt mit, das Ende nicht.",
          ein=[["JavaScript"], ["Haus"]],
          falsch=['const wort = input()\nconsole.log(wort[0])\n']),
        A("Enthalten?", "Das Programm liest ein Wort ein. Kommt darin \"sch\" vor, gibt es ja aus, sonst nein.",
          'const wort = input("Wort: ")\nif (wort.includes("sch")) {\n    console.log("ja")\n} else {\n    console.log("nein")\n}\n',
          "Es gibt eine Frage an den Text, ob ein Stück darin vorkommt. Danach zwei mögliche Ausgaben.",
          ein=[["Schule"], ["schule"], ["Haus"]],
          falsch=['const wort = input()\nconsole.log("ja")\n']),
        A("Linie", "Das Programm liest eine Anzahl ein. Zuerst eine Zeile mit dem Wort Sterne und der Anzahl, danach eine Zeile mit genau so vielen Sternen.",
          'const n = Number(input("Anzahl: "))\nconsole.log("Sterne", n)\nconsole.log("*".repeat(n))\n',
          "Ein einzelnes Zeichen lässt sich vervielfachen. Die Anzahl steht schon in der ersten Zeile.",
          ein=[["1"], ["5"], ["12"]],
          falsch=['console.log("*****")\n']),
        A("Initialen", "Das Programm liest Vorname und Nachname ein und gibt die beiden Anfangsbuchstaben direkt hintereinander in Großbuchstaben aus, zum Beispiel LM.",
          'const vor = input("Vorname: ")\nconst nach = input("Nachname: ")\nconsole.log((vor[0] + nach[0]).toUpperCase())\n',
          "Von jedem Wort das erste Zeichen, dann zusammen, dann groß.",
          ein=[["lena", "berg"], ["Max", "Mustermann"]],
          falsch=['const vor = input()\nconst nach = input()\nconsole.log(vor + nach)\n']),
    ]))

GLOSSARY += [
    begriff("length", "Die Anzahl der Zeichen eines Textes oder der Einträge eines Arrays.", '"Haus".length'),
    begriff("slice", "Ein Stück aus einem Text, vom Start bis vor das Ende.", '"Java".slice(0, 2)'),
    begriff("toUpperCase", "Liefert den Text in Großbuchstaben.", '"hallo".toUpperCase()'),
    begriff("includes", "Prüft, ob ein Stück im Text vorkommt.", '"schule".includes("sch")'),
    begriff("repeat", "Hängt einen Text mehrfach aneinander.", '"ha".repeat(3)'),
]
