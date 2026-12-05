# Stufe 2 – Kontrollstrukturen (l07–l12), JavaScript
from baukasten import A, Q, R, OHNE, WHILE, FOR, LISTE, IF, c, lektion, begriff

LESSONS = []
GLOSSARY = []

VERGLEICH = [R(r"[<>]=?|===|!==", "Vergleiche die Werte, statt das Ergebnis fest einzutippen.")]

LESSONS.append(lektion(
    "l07", "Vergleiche und Wahrheitswerte", 2,
    "Programme müssen Werte vergleichen können, bevor sie später Entscheidungen treffen.",
    """
## Vergleiche
Ein Vergleich ergibt `true` oder `false`.

- `>` größer, `<` kleiner, `>=` mindestens, `<=` höchstens
- `===` genau gleich, `!==` nicht gleich
- `=` speichert. `===` vergleicht. Das zu verwechseln ist ein häufiger Fehler.

`"8" === 8` ist `false`, weil Text und Zahl verschiedene Typen sind.

## Verknüpfen
- `&&` heißt: beide Seiten müssen stimmen
- `||` heißt: eine Seite reicht
- `!` dreht den Wahrheitswert um: `!true` ist `false`

Klammern machen die Reihenfolge klar: `(a > 0) && (b > 0)`.
""",
    'console.log(8 > 3)\nconsole.log(8 === 8)\nconsole.log("8" === 8)\nconsole.log(true && false)\nconsole.log(false || true)\nconsole.log(!(5 < 3))\n',
    "=== vergleicht, = speichert. && verlangt beides, || reicht eine Seite.",
    [
        Q("Was ergibt 5 === 5?", ["5", "true", "false", "10"], 1, "Beide Seiten sind gleich, also true."),
        Q("Was ergibt \"3\" === 3?", ["true", "false", "3", "einen Fehler"], 1, "Text und Zahl sind nicht genau gleich."),
        Q("Was bedeutet a && b?", ["a oder b", "a und b, beide müssen stimmen", "a plus b", "nicht a"], 1, "&& ist die Und-Verknüpfung."),
    ],
    [
        A("Größer?", "Speichere 8 und 3. Gib aus, ob die erste Zahl größer ist als die zweite.",
          c('''
            const a = 8
            const b = 3
            console.log(a > b)
          '''),
          "Stell die beiden Namen mit einem Vergleichszeichen dazwischen.",
          req=VERGLEICH,
          alt=[c('''
            const a = 8
            const b = 3
            console.log(b < a)
          ''')],
          falsch=[c('''
            const a = 8
            const b = 3
            console.log(a < b)
          ''')]),
        A("Genau gleich", "Speichere die Texte Lena und Lena. Gib aus, ob sie genau gleich sind. Darunter speichere Lena und lena und gib aus, ob die genau gleich sind.",
          c('''
            const a = "Lena"
            const b = "Lena"
            console.log(a === b)
            const c = "lena"
            console.log(a === c)
          '''),
          "Groß- und Kleinschreibung zählt beim genauen Vergleich.",
          req=VERGLEICH,
          falsch=[c('''
            console.log(true)
            console.log(true)
          ''')]),
        A("Beide Bedingungen", "Das Programm liest ein Alter und danach ja oder nein ein (ob ein Ticket da ist). Gib true aus, wenn das Alter mindestens 18 ist und das Ticket ja lautet, sonst false.",
          c('''
            const alter = Number(input("Alter: "))
            const ticket = input("Ticket: ")
            console.log(alter >= 18 && ticket === "ja")
          '''),
          "Beide Teile müssen stimmen. Das Und verknüpft sie.",
          ein=[["20", "ja"], ["17", "ja"], ["20", "nein"], ["18", "ja"]],
          req=VERGLEICH,
          alt=[c('''
            const alter = Number(input("Alter: "))
            const ticket = input("Ticket: ")
            console.log((alter > 17) && (ticket === "ja"))
          ''')],
          falsch=[c('''
            const alter = Number(input("Alter: "))
            const ticket = input("Ticket: ")
            console.log(alter >= 18 || ticket === "ja")
          ''')]),
        A("Im Bereich", "Das Programm liest eine ganze Zahl ein. Gib true aus, wenn sie zwischen 1 und 10 liegt, einschließlich 1 und 10. Sonst false.",
          c('''
            const n = Number(input("Zahl: "))
            console.log(n >= 1 && n <= 10)
          '''),
          "Die Zahl muss mindestens 1 und höchstens 10 sein.",
          ein=[["1"], ["10"], ["0"], ["11"], ["5"]],
          req=VERGLEICH,
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log(n > 1 && n < 10)
          ''')]),
        A("Verschieden", "Das Programm liest zwei Wörter ein. Gib true aus, wenn sie nicht genau gleich sind, sonst false.",
          c('''
            const a = input("Erstes Wort: ")
            const b = input("Zweites Wort: ")
            console.log(a !== b)
          '''),
          "Es gibt einen Vergleich für ungleich.",
          ein=[["Haus", "Haus"], ["Haus", "Baum"], ["ja", "Ja"]],
          req=VERGLEICH,
          alt=[c('''
            const a = input("Erstes Wort: ")
            const b = input("Zweites Wort: ")
            console.log(!(a === b))
          ''')],
          falsch=[c('''
            const a = input("Erstes Wort: ")
            const b = input("Zweites Wort: ")
            console.log(a === b)
          ''')]),
        A("Nicht ja", "Das Programm liest ein Wort ein. Gib true aus, wenn das Wort nicht genau ja ist.",
          c('''
            const wort = input("Wort: ")
            console.log(wort !== "ja")
          '''),
          "Drehe die Frage um, oder vergleiche auf ungleich.",
          ein=[["nein"], ["ja"], ["Ja"]],
          req=VERGLEICH,
          falsch=[c('''
            const wort = input("Wort: ")
            console.log(wort === "ja")
          ''')]),
        A("Wochenende", "Das Programm liest einen Wochentag in Kleinbuchstaben ein. Gib true aus, wenn es samstag oder sonntag ist.",
          c('''
            const tag = input("Tag: ")
            console.log(tag === "samstag" || tag === "sonntag")
          '''),
          "Eine der beiden Seiten reicht. Dafür gibt es Oder.",
          ein=[["samstag"], ["sonntag"], ["montag"], ["Sonntag"]],
          req=VERGLEICH,
          falsch=[c('''
            const tag = input("Tag: ")
            console.log(tag === "samstag" && tag === "sonntag")
          ''')]),
        A("Aufsteigend", "Das Programm liest drei ganze Zahlen ein. Gib true aus, wenn sie aufsteigend sortiert sind: die erste höchstens so groß wie die zweite, und die zweite höchstens so groß wie die dritte. Gleiche Nachbarn sind erlaubt.",
          c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            const c = Number(input("c: "))
            console.log(a <= b && b <= c)
          '''),
          "Zwei Vergleiche, beide müssen stimmen.",
          ein=[["1", "2", "3"], ["2", "2", "2"], ["3", "2", "1"], ["1", "3", "2"]],
          req=VERGLEICH,
          alt=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            const c = Number(input("c: "))
            console.log((a < b || a === b) && (b < c || b === c))
          ''')],
          falsch=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            const c = Number(input("c: "))
            console.log(a < b && b < c)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Vergleich", "Ein Ausdruck wie > oder ===. Das Ergebnis ist true oder false.", "8 > 3"),
    begriff("&&", "Und. Beide Seiten müssen true sein.", "alter >= 18 && ticket === \"ja\""),
    begriff("||", "Oder. Eine wahre Seite reicht.", "tag === \"samstag\" || tag === \"sonntag\""),
    begriff("!", "Dreht true und false um.", "!false"),
]

LESSONS.append(lektion(
    "l08", "Entscheidungen", 2,
    "Ein Programm soll je nach Lage einen anderen Weg nehmen.",
    """
## if
```
if (alter >= 18) {
    console.log("voll")
} else if (alter >= 6) {
    console.log("ermäßigt")
} else {
    console.log("frei")
}
```
Zuerst die runde Bedingung. Stimmt sie, läuft der Block in den geschweiften Klammern. `else if` prüft die nächste Bedingung nur, wenn die vorherigen nicht stimmten. `else` fängt alles auf, was übrig bleibt.

Die Reihenfolge zählt. Die erste passende Bedingung gewinnt.
""",
    'const alter = 15\nif (alter >= 18) {\n    console.log("voll")\n} else if (alter >= 6) {\n    console.log("ermäßigt")\n} else {\n    console.log("frei")\n}\n',
    "Jede Entscheidung braucht geschweifte Klammern. else if prüft die nächste Möglichkeit.",
    [
        Q("Wann läuft der else-Block?", ["immer", "nur wenn keine Bedingung davor gestimmt hat", "nur bei Zahlen", "nie"], 1,
          "else ist der Rest, wenn if und else if nicht gepasst haben."),
        Q("Was passiert, wenn zwei Bedingungen stimmen würden?", ["beide Blöcke laufen", "nur der erste passende Block", "ein Fehler", "der letzte Block"], 1,
          "Die Prüfung stoppt beim ersten Treffer."),
        Q("Wozu dienen die geschweiften Klammern?", ["Sie vergleichen", "Sie fassen die Zeilen eines Zweiges zusammen", "Sie lesen eine Eingabe", "Sie beenden das Programm"], 1,
          "Der Block in { } gehört zu dieser Entscheidung."),
    ],
    [
        A("Vorzeichen", "Das Programm liest eine ganze Zahl ein. Ist sie größer als 0, gib positiv aus. Ist sie kleiner als 0, gib negativ aus. Bei 0 gib null aus.",
          c('''
            const n = Number(input("Zahl: "))
            if (n > 0) {
                console.log("positiv")
            } else if (n < 0) {
                console.log("negativ")
            } else {
                console.log("null")
            }
          '''),
          "Drei Wege. Der letzte bleibt für die Null.",
          ein=[["4"], ["-2"], ["0"]],
          req=[IF],
          alt=[c('''
            const n = Number(input("Zahl: "))
            if (n === 0) {
                console.log("null")
            } else if (n > 0) {
                console.log("positiv")
            } else {
                console.log("negativ")
            }
          ''')],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            if (n > 0) {
                console.log("positiv")
            } else {
                console.log("negativ")
            }
          ''')]),
        A("Gerade Zahl", "Das Programm liest eine ganze Zahl ein. Gib aus, ob sie gerade oder ungerade ist, in der Form 4 ist gerade.",
          c('''
            const n = Number(input("Zahl: "))
            if (n % 2 === 0) {
                console.log(n + " ist gerade")
            } else {
                console.log(n + " ist ungerade")
            }
          '''),
          "Eine Zahl ist gerade, wenn beim Teilen durch 2 nichts übrig bleibt.",
          ein=[["4"], ["7"], ["0"], ["15"]],
          req=[IF],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log(n + " ist gerade")
          ''')]),
        A("Eintritt", "Kinder unter 6 zahlen nichts, ab 6 und unter 18 zahlen sie ermäßigt, ab 18 voll. Das Programm liest das Alter ein und gibt frei, ermäßigt oder voll aus.",
          c('''
            const alter = Number(input("Alter: "))
            if (alter < 6) {
                console.log("frei")
            } else if (alter < 18) {
                console.log("ermäßigt")
            } else {
                console.log("voll")
            }
          '''),
          "Prüfe die jüngste Gruppe zuerst.",
          ein=[["5"], ["6"], ["17"], ["18"], ["40"]],
          req=[IF],
          falsch=[c('''
            const alter = Number(input("Alter: "))
            if (alter < 18) {
                console.log("frei")
            } else {
                console.log("voll")
            }
          ''')]),
        A("Note", "Das Programm liest Punkte von 0 bis 100 ein. Ab 90 ist die Note sehr gut, ab 75 gut, ab 60 befriedigend, ab 50 ausreichend, darunter mangelhaft. Schreib die Note hinter das Wort Note.",
          c('''
            const punkte = Number(input("Punkte: "))
            if (punkte >= 90) {
                console.log("Note: sehr gut")
            } else if (punkte >= 75) {
                console.log("Note: gut")
            } else if (punkte >= 60) {
                console.log("Note: befriedigend")
            } else if (punkte >= 50) {
                console.log("Note: ausreichend")
            } else {
                console.log("Note: mangelhaft")
            }
          '''),
          "Fang bei der höchsten Grenze an.",
          ein=[["90"], ["75"], ["60"], ["50"], ["49"]],
          req=[IF],
          falsch=[c('''
            const punkte = Number(input("Punkte: "))
            if (punkte >= 50) {
                console.log("Note: sehr gut")
            } else {
                console.log("Note: mangelhaft")
            }
          ''')]),
        A("Die größere Zahl", "Das Programm liest zwei ganze Zahlen ein und gibt die größere aus. Sind sie gleich, gib diese Zahl aus. Schreib davor das Wort Größer.",
          c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            if (a >= b) {
                console.log("Größer:", a)
            } else {
                console.log("Größer:", b)
            }
          '''),
          "Vergleiche die beiden Zahlen und gib den Gewinner aus.",
          ein=[["3", "9"], ["9", "3"], ["4", "4"]],
          req=[IF],
          alt=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            if (b > a) {
                console.log("Größer:", b)
            } else {
                console.log("Größer:", a)
            }
          ''')],
          falsch=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Größer:", a)
          ''')]),
        A("Ampel", "Das Programm liest eine Farbe ein: rot, gelb oder grün. rot wird Halt, gelb wird Warte, grün wird Geh. Bei jeder anderen Farbe kommt Unbekannt.",
          c('''
            const farbe = input("Farbe: ")
            if (farbe === "rot") {
                console.log("Halt")
            } else if (farbe === "gelb") {
                console.log("Warte")
            } else if (farbe === "grün") {
                console.log("Geh")
            } else {
                console.log("Unbekannt")
            }
          '''),
          "Ein Zweig pro Farbe, und ein Rest für alles andere.",
          ein=[["rot"], ["gelb"], ["grün"], ["blau"]],
          req=[IF],
          falsch=[c('''
            const farbe = input("Farbe: ")
            console.log("Halt")
          ''')]),
        A("Versand", "Ab einem Warenwert von 20 Euro ist der Versand kostenlos, darunter kostet er 3 Euro. Das Programm liest den Warenwert ein und gibt den zu zahlenden Betrag mit zwei Nachkommastellen aus, hinter den Worten Zu zahlen.",
          c('''
            const wert = Number(input("Warenwert: "))
            let extra = 0
            if (wert < 20) {
                extra = 3
            }
            console.log("Zu zahlen:", (wert + extra).toFixed(2))
          '''),
          "Nur unter der Grenze kommt etwas dazu. Die Ausgabe bekommt zwei Stellen nach dem Punkt.",
          ein=[["10"], ["20"], ["19.5"], ["100"]],
          req=[IF],
          falsch=[c('''
            const wert = Number(input("Warenwert: "))
            console.log("Zu zahlen:", wert.toFixed(2))
          ''')]),
        A("Schaltjahr", "Ein Jahr ist hier ein Schaltjahr, wenn es durch 4 teilbar ist. Das Programm liest eine Jahreszahl ein und gibt sie aus, danach das Wort Schaltjahr. Sonst gibt es die Jahreszahl und danach kein Schaltjahr aus.",
          c('''
            const jahr = Number(input("Jahr: "))
            if (jahr % 4 === 0) {
                console.log(jahr + ": Schaltjahr")
            } else {
                console.log(jahr + ": kein Schaltjahr")
            }
          '''),
          "Teilbar heißt: beim Teilen bleibt kein Rest. Die Jahreszahl steht in der Ausgabe.",
          ein=[["2024"], ["2023"], ["2000"], ["2018"]],
          req=[IF],
          alt=[c('''
            const jahr = Number(input("Jahr: "))
            if (jahr % 4 !== 0) {
                console.log(jahr + ": kein Schaltjahr")
            } else {
                console.log(jahr + ": Schaltjahr")
            }
          ''')],
          falsch=[c('''
            const jahr = Number(input("Jahr: "))
            console.log("Jahr ist ein Schaltjahr")
          ''')]),
    ]))

GLOSSARY += [
    begriff("if", "Führt einen Block nur aus, wenn die Bedingung true ist.", "if (n > 0) { }"),
    begriff("else", "Der Block, der läuft, wenn keine Bedingung davor gestimmt hat.", "else { }"),
    begriff("else if", "Prüft eine weitere Bedingung, wenn die vorherigen nicht stimmten.", "else if (n < 0) { }"),
]

LESSONS.append(lektion(
    "l09", "Wiederholen mit while", 2,
    "Was sich wiederholt, soll das Programm selbst zählen, nicht du.",
    """
## while
```
let i = 1
while (i <= 5) {
    console.log(i)
    i = i + 1
}
```
Vor jedem Durchlauf wird die Bedingung geprüft. Stimmt sie, läuft der Block, danach wieder von vorn. Irgendwann muss sich etwas ändern, sonst hört die Schleife nie auf.

`break` beendet die Schleife sofort, auch wenn die Bedingung noch stimmen würde.
""",
    'let i = 1\nwhile (i <= 3) {\n    console.log(i)\n    i = i + 1\n}\nconsole.log("fertig")\n',
    "Der Zähler braucht einen Startwert und muss im Block größer oder kleiner werden.",
    [
        Q("Wann wird die Bedingung geprüft?", ["nur einmal am Anfang", "vor jedem Durchlauf", "nur am Ende", "nie"], 1,
          "while schaut vor jedem Durchlauf hin."),
        Q("Was passiert ohne Änderung des Zählers, wenn die Bedingung true bleibt?", ["die Schleife endet sofort", "sie läuft immer weiter", "es gibt automatisch 10 Durchläufe", "der Zähler wird selbst erhöht"], 1,
          "Du musst den Zustand im Block selbst verändern."),
        Q("Was macht break?", ["überspringt eine Zeile", "beendet die Schleife sofort", "startet bei 0", "gibt true aus"], 1,
          "break springt hinter die Schleife."),
    ],
    [
        A("Von 1 bis 5", "Gib die Zahlen 1, 2, 3, 4 und 5 aus, jede in einer eigenen Zeile.",
          c('''
            let i = 1
            while (i <= 5) {
                console.log(i)
                i = i + 1
            }
          '''),
          "Ein Zähler, eine Grenze, und nach der Ausgabe wird weitergezählt.",
          req=[WHILE],
          alt=[c('''
            let i = 0
            while (i < 5) {
                i = i + 1
                console.log(i)
            }
          ''')],
          falsch=[c('''
            console.log(1)
            console.log(2)
            console.log(3)
          ''')]),
        A("Countdown", "Gib 5, 4, 3, 2, 1 aus, jede Zahl in einer Zeile. Danach die Zeile Start.",
          c('''
            let i = 5
            while (i >= 1) {
                console.log(i)
                i = i - 1
            }
            console.log("Start")
          '''),
          "Diesmal wird der Zähler kleiner. Die letzte Zeile steht hinter der Wiederholung.",
          req=[WHILE],
          falsch=[c('''
            let i = 5
            while (i >= 1) {
                console.log(i)
                i = i - 1
            }
          ''')]),
        A("Summe bis n", "Das Programm liest eine ganze Zahl n ab 1 ein. Es addiert alle ganzen Zahlen von 1 bis n und gibt die Summe hinter dem Wort Summe aus.",
          c('''
            const n = Number(input("n: "))
            let i = 1
            let summe = 0
            while (i <= n) {
                summe = summe + i
                i = i + 1
            }
            console.log("Summe:", summe)
          '''),
          "Ein zweiter Name merkt sich die laufende Summe.",
          ein=[["5"], ["1"], ["10"]],
          req=[WHILE, OHNE("15", "55")],
          falsch=[c('''
            const n = Number(input("n: "))
            console.log("Summe:", n)
          ''')]),
        A("Verdoppeln", "Starte bei 1. Gib die Zahl aus und verdopple sie, solange sie höchstens 100 ist. 100 selbst kommt nicht vor, die letzte Zeile ist 64.",
          c('''
            let n = 1
            while (n <= 100) {
                console.log(n)
                n = n * 2
            }
          '''),
          "Gib erst aus, dann verdopple. Die Bedingung schaut vor dem nächsten Durchlauf hin.",
          req=[WHILE, OHNE("64")],
          falsch=[c('''
            console.log(1)
            console.log(2)
            console.log(4)
          ''')]),
        A("Bis stopp", "Das Programm liest immer wieder eine Zeile ein. Ist die Zeile stopp, hört es auf. Jede andere Zeile ist eine ganze Zahl und wird addiert. Am Ende steht die Summe hinter dem Wort Summe. Kommt sofort stopp, ist die Summe 0.",
          c('''
            let summe = 0
            let zeile = input("Zahl oder stopp: ")
            while (zeile !== "stopp") {
                summe = summe + Number(zeile)
                zeile = input("Zahl oder stopp: ")
            }
            console.log("Summe:", summe)
          '''),
          "Lies die nächste Zeile am Ende des Durchlaufs, sonst fragst du nie wieder.",
          ein=[["3", "4", "stopp"], ["10", "stopp"], ["stopp"]],
          req=[WHILE],
          alt=[c('''
            let summe = 0
            while (true) {
                const zeile = input("Zahl oder stopp: ")
                if (zeile === "stopp") {
                    break
                }
                summe = summe + Number(zeile)
            }
            console.log("Summe:", summe)
          ''')],
          falsch=[c('''
            const zeile = input("Zahl oder stopp: ")
            console.log("Summe:", Number(zeile))
          ''')]),
        A("Quersumme", "Das Programm liest eine ganze Zahl ab 0 ein. Die Quersumme ist die Summe ihrer Ziffern. Gib sie hinter dem Wort Quersumme aus.",
          c('''
            let n = Number(input("Zahl: "))
            let summe = 0
            while (n > 0) {
                summe = summe + (n % 10)
                n = Math.floor(n / 10)
            }
            console.log("Quersumme:", summe)
          '''),
          "Die letzte Ziffer ist der Rest beim Teilen durch 10. Danach schneidest du sie ab.",
          ein=[["123"], ["9"], ["999"], ["0"]],
          req=[WHILE],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Quersumme:", n)
          ''')]),
        A("Schritte bis 1", "Starte bei der eingelesenen ganzen Zahl ab 1. Solange sie nicht 1 ist: ist sie gerade, halbiere sie, sonst nimm sie mal 3 und zähle 1 dazu. Gib aus, wie viele solche Schritte bis zur 1 nötig sind, hinter dem Wort Schritte. Bei der Startzahl 1 sind es 0.",
          c('''
            let n = Number(input("Zahl: "))
            let schritte = 0
            while (n !== 1) {
                if (n % 2 === 0) {
                    n = n / 2
                } else {
                    n = n * 3 + 1
                }
                schritte = schritte + 1
            }
            console.log("Schritte:", schritte)
          '''),
          "Zähle jeden Schritt. Die Schleife endet, wenn die Zahl 1 geworden ist.",
          ein=[["1"], ["6"], ["3"]],
          req=[WHILE],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Schritte:", n)
          ''')]),
        A("Kleinste Summe", "Das Programm liest eine Zielzahl ab 1 ein. Finde das kleinste n, sodass 1 + 2 + … + n mindestens das Ziel erreicht. Gib dieses n hinter dem Buchstaben n aus.",
          c('''
            const ziel = Number(input("Ziel: "))
            let n = 0
            let summe = 0
            while (summe < ziel) {
                n = n + 1
                summe = summe + n
            }
            console.log("n:", n)
          '''),
          "Addiere 1, dann 2, dann 3, bis die Summe das Ziel erreicht oder übersteigt.",
          ein=[["1"], ["10"], ["11"]],
          req=[WHILE],
          falsch=[c('''
            const ziel = Number(input("Ziel: "))
            console.log("n:", ziel)
          ''')]),
    ]))

GLOSSARY += [
    begriff("while", "Wiederholt einen Block, solange die Bedingung vor dem Durchlauf true ist.", "while (i <= 5) { }"),
    begriff("Zähler", "Eine Variable, die in der Schleife mitzählt.", "i = i + 1"),
    begriff("break", "Beendet die umgebende Schleife sofort.", "break"),
]

LESSONS.append(lektion(
    "l10", "Zählen mit for", 2,
    "Wenn du weißt, wie oft oder worüber du gehst, ist for die passende Wiederholung.",
    """
## Zählschleife
```
for (let i = 1; i <= 5; i = i + 1) {
    console.log(i)
}
```
In den Klammern stehen Start, Bedingung und der Schritt nach jedem Durchlauf.

## Über Werte gehen
```
const namen = ["Lena", "Tom"]
for (const name of namen) {
    console.log(name)
}
```
`for ... of` liefert nacheinander jeden Eintrag. Bei einem Text liefert es nacheinander jedes Zeichen.
""",
    'for (let i = 1; i <= 3; i = i + 1) {\n    console.log(i)\n}\nconst namen = ["Lena", "Tom"]\nfor (const name of namen) {\n    console.log(name)\n}\n',
    "for (Start; Bedingung; Schritt). for ... of geht Eintrag für Eintrag.",
    [
        Q("Welche drei Teile stehen in den Klammern einer Zählschleife?", ["nur die Bedingung", "Start, Bedingung, Schritt", "nur der Start", "Text, Zahl, Wahrheitswert"], 1,
          "So ist der Zähler vollständig beschrieben."),
        Q("Was liefert for ... of bei einem Text?", ["nur das erste Zeichen", "nacheinander jedes Zeichen", "die Länge", "den Text rückwärts"], 1,
          "Jedes Zeichen ist ein Durchlauf."),
        Q("Wann läuft der Schritt i = i + 1?", ["vor der Bedingung", "nach jedem Durchlauf", "nur einmal", "nie"], 1,
          "Erst der Block, dann der Schritt, dann wieder die Bedingung."),
    ],
    [
        A("Eins bis zehn", "Gib die Zahlen von 1 bis 10 aus, jede in einer eigenen Zeile.",
          c('''
            for (let i = 1; i <= 10; i = i + 1) {
                console.log(i)
            }
          '''),
          "Der Zähler startet bei 1 und läuft, solange er höchstens 10 ist.",
          req=[FOR],
          alt=[c('''
            const zahlen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
            for (const z of zahlen) {
                console.log(z)
            }
          ''')],
          falsch=[c('''
            console.log(10)
          ''')]),
        A("Gerade bis n", "Das Programm liest eine ganze Zahl n ab 2 ein. Gib zuerst eine Zeile aus: Bis und danach n. Darunter alle geraden Zahlen von 2 bis n, jede in einer Zeile. Ist n ungerade, endet die Liste bei der größten geraden Zahl darunter.",
          c('''
            const n = Number(input("n: "))
            console.log("Bis", n)
            for (let i = 2; i <= n; i = i + 2) {
                console.log(i)
            }
          '''),
          "Der Schritt kann 2 sein, dann triffst du nur die geraden Zahlen.",
          ein=[["10"], ["7"], ["2"]],
          req=[FOR],
          falsch=[c('''
            const n = Number(input("n: "))
            console.log("Bis", n)
          ''')]),
        A("Einmaleins", "Das Programm liest eine ganze Zahl n ein. Gib eine Zeile aus: Reihe, dann n, dann die zehn Produkte von 1 mal n bis 10 mal n, durch Leerzeichen getrennt.",
          c('''
            const n = Number(input("n: "))
            const teile = []
            for (let i = 1; i <= 10; i = i + 1) {
                teile.push(String(i * n))
            }
            console.log("Reihe " + n + ":", teile.join(" "))
          '''),
          "Sammle die zehn Produkte und setze sie mit Leerzeichen zu einer Zeile zusammen.",
          ein=[["3"], ["12"]],
          req=[FOR],
          falsch=[c('''
            const n = Number(input("n: "))
            console.log("Reihe " + n + ":", n)
          ''')]),
        A("Namensliste", "In dem Programm stehen die Namen Lena, Tom und Ida. Gib jeden Namen in einer eigenen Zeile aus.",
          c('''
            const namen = ["Lena", "Tom", "Ida"]
            for (const name of namen) {
                console.log(name)
            }
          '''),
          "Leg die Namen zusammen ab und geh sie der Reihe nach durch.",
          req=[FOR, LISTE],
          alt=[c('''
            const namen = ["Lena", "Tom", "Ida"]
            for (let i = 0; i < namen.length; i = i + 1) {
                console.log(namen[i])
            }
          ''')],
          falsch=[c('''
            console.log("niemand")
          ''')]),
        A("Summe einer Liste", "Die Zahlen 4, 7, 1 und 8 stehen im Programm. Gib ihre Summe hinter dem Wort Summe aus.",
          c('''
            const zahlen = [4, 7, 1, 8]
            let summe = 0
            for (const z of zahlen) {
                summe = summe + z
            }
            console.log("Summe:", summe)
          '''),
          "Geh jeden Eintrag durch und addiere ihn auf einen Startwert 0.",
          req=[FOR, LISTE, OHNE("20")],
          falsch=[c('''
            console.log("Summe:", 4)
          ''')]),
        A("Dreieck", "Gib vier Zeilen Sterne aus. Zeile 1 hat einen Stern, jede weitere Zeile einen mehr, bis zu vier Sternen.",
          c('''
            for (let i = 1; i <= 4; i = i + 1) {
                console.log("*".repeat(i))
            }
          '''),
          "Die Zeilennummer ist gleichzeitig die Anzahl der Sterne.",
          req=[FOR, OHNE("****")],
          falsch=[c('''
            console.log("kein Stern")
          ''')]),
        A("Buchstabe a", "Das Programm liest ein Wort ein und zählt, wie oft der Buchstabe a oder A darin vorkommt. Gib die Anzahl hinter dem Wort Anzahl aus.",
          c('''
            const wort = input("Wort: ")
            let anzahl = 0
            for (const zeichen of wort) {
                if (zeichen === "a" || zeichen === "A") {
                    anzahl = anzahl + 1
                }
            }
            console.log("Anzahl:", anzahl)
          '''),
          "Geh Zeichen für Zeichen. Großes und kleines a zählen beide.",
          ein=[["Banane"], ["Zoo"], ["Ananas"]],
          req=[FOR],
          falsch=[c('''
            const wort = input("Wort: ")
            console.log("Anzahl:", wort.length)
          ''')]),
        A("Rechteck", "Das Programm liest zuerst die Breite und dann die Höhe ein, beides ganze Zahlen ab 1. Gib zuerst eine Zeile Feld, dann Breite, dann Höhe aus, zum Beispiel Feld 3 2. Darunter so viele Zeilen wie die Höhe sagt, und in jeder Zeile so viele Rauten wie die Breite sagt.",
          c('''
            const breite = Number(input("Breite: "))
            const hoehe = Number(input("Höhe: "))
            console.log("Feld", breite, hoehe)
            for (let zeile = 0; zeile < hoehe; zeile = zeile + 1) {
                console.log("#".repeat(breite))
            }
          '''),
          "Die erste Zeile nennt die Maße. Die Wiederholung erzeugt die Rautenzeilen.",
          ein=[["3", "2"], ["1", "1"], ["4", "1"]],
          req=[FOR],
          falsch=[c('''
            const breite = Number(input("Breite: "))
            const hoehe = Number(input("Höhe: "))
            console.log("Feld", breite, hoehe)
          ''')]),
    ]))

GLOSSARY += [
    begriff("for", "Zählschleife mit Start, Bedingung und Schritt.", "for (let i = 1; i <= 5; i = i + 1) { }"),
    begriff("for...of", "Geht der Reihe nach durch die Einträge eines Arrays oder die Zeichen eines Textes.", "for (const name of namen) { }"),
    begriff("Array", "Eine Liste von Werten in eckigen Klammern. Die Zählung beginnt bei 0.", '["Lena", "Tom"]'),
]

LESSONS.append(lektion(
    "l11", "Arrays", 2,
    "Mehrere Werte gehören unter einen Namen, wenn sie zusammengehören.",
    """
## Anlegen und lesen
```
const zahlen = [4, 7, 1]
console.log(zahlen.length)
console.log(zahlen[0])
console.log(zahlen[zahlen.length - 1])
```
`length` ist die Anzahl. Der Index 0 ist der erste Eintrag, der letzte hat den Index `length - 1`.

Ein Array wird nicht dadurch länger, dass du einen fernen Index beschreibst, ohne die Lücken zu füllen. In dieser Lektion legst du die Werte direkt in die Klammern oder hängst sie hinten an.
""",
    'const zahlen = [4, 7, 1]\nconsole.log(zahlen.length)\nconsole.log(zahlen[0])\nconsole.log(zahlen[zahlen.length - 1])\n',
    "Index 0 ist der erste Wert. Der letzte Index ist length - 1.",
    [
        Q("Welchen Index hat der erste Eintrag?", ["1", "0", "length", "-1"], 1, "Gezählt wird ab 0."),
        Q("Wie viele Einträge hat [4, 7, 1]?", ["2", "3", "4", "1"], 1, "length zählt die Einträge, hier 3."),
        Q("Wie erreichst du den letzten Eintrag, ohne seine Position auswendig zu wissen?", ["[1]", "[length]", "[length - 1]", "[-0]"], 2,
          "Der letzte Index ist immer eins kleiner als die Länge."),
    ],
    [
        A("Drei Früchte", "Leg die Früchte Apfel, Birne und Kiwi ab. Gib zuerst die Anzahl aus, darunter die drei Namen durch Komma und Leerzeichen getrennt in einer Zeile.",
          c('''
            const obst = ["Apfel", "Birne", "Kiwi"]
            console.log(obst.length)
            console.log(obst.join(", "))
          '''),
          "Die Länge ist eine Eigenschaft der Liste. Die Einträge lassen sich mit einem Trennzeichen verbinden.",
          req=[LISTE],
          alt=[c('''
            const obst = ["Apfel", "Birne", "Kiwi"]
            console.log(obst.length)
            console.log(obst[0] + ", " + obst[1] + ", " + obst[2])
          ''')],
          falsch=[c('''
            console.log("Apfel, Birne, Kiwi")
          ''')]),
        A("Erstes und letztes Wort", "Das Programm liest eine Zeile mit mindestens zwei Wörtern ein, getrennt durch einzelne Leerzeichen. Gib das erste Wort aus, darunter das letzte.",
          c('''
            const woerter = input("Wörter: ").split(" ")
            console.log(woerter[0])
            console.log(woerter[woerter.length - 1])
          '''),
          "Zerlege die Zeile an den Leerzeichen. Der letzte Index ist Länge minus 1.",
          ein=[["rot grün blau"], ["nur zwei"], ["Alpha Beta Gamma Delta"]],
          req=[LISTE],
          falsch=[c('''
            const zeile = input("Wörter: ")
            console.log(zeile)
          ''')]),
        A("Summe einer Zeile", "Das Programm liest eine Zeile mit ganzen Zahlen ein, getrennt durch Leerzeichen. Gib die Summe hinter dem Wort Summe aus.",
          c('''
            const teile = input("Zahlen: ").split(" ")
            let summe = 0
            for (const teil of teile) {
                summe = summe + Number(teil)
            }
            console.log("Summe:", summe)
          '''),
          "Erst zerlegen, dann jeden Teil in eine Zahl verwandeln und addieren.",
          ein=[["4 7 1"], ["10"], ["2 2 2 2"]],
          req=[LISTE],
          falsch=[c('''
            const teile = input("Zahlen: ").split(" ")
            console.log("Summe:", teile.length)
          ''')]),
        A("Größte Zahl", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Gib die größte hinter dem Wort Maximum aus.",
          c('''
            const teile = input("Zahlen: ").split(" ")
            let max = Number(teile[0])
            for (const teil of teile) {
                const z = Number(teil)
                if (z > max) {
                    max = z
                }
            }
            console.log("Maximum:", max)
          '''),
          "Merk dir den ersten Wert und ersetze ihn, sobald ein größerer kommt.",
          ein=[["4 9 2"], ["5"], ["-2 -8 -1"]],
          req=[LISTE, IF],
          alt=[c('''
            const teile = input("Zahlen: ").split(" ")
            let max = Number(teile[0])
            for (let i = 1; i < teile.length; i = i + 1) {
                if (Number(teile[i]) > max) {
                    max = Number(teile[i])
                }
            }
            console.log("Maximum:", max)
          ''')],
          falsch=[c('''
            const teile = input("Zahlen: ").split(" ")
            console.log("Maximum:", teile[0])
          ''')]),
        A("Stadt gesucht", "Im Programm stehen die Städte Köln, Rom, Oslo und Bern. Das Programm liest einen Namen ein. Kommt er genau so vor, gib ja aus, sonst nein.",
          c('''
            const staedte = ["Köln", "Rom", "Oslo", "Bern"]
            const name = input("Stadt: ")
            if (staedte.includes(name)) {
                console.log("ja")
            } else {
                console.log("nein")
            }
          '''),
          "Eine Liste kann gefragt werden, ob ein Wert darin vorkommt.",
          ein=[["Rom"], ["Berlin"], ["oslo"], ["Bern"]],
          req=[LISTE, IF],
          falsch=[c('''
            const name = input("Stadt: ")
            console.log("ja")
          ''')]),
        A("Rückwärts", "Das Programm liest drei Wörter ein, jedes in einer eigenen Zeile. Gib sie in umgekehrter Reihenfolge aus, in einer Zeile, mit Leerzeichen getrennt.",
          c('''
            const woerter = [input("1: "), input("2: "), input("3: ")]
            console.log(woerter[2], woerter[1], woerter[0])
          '''),
          "Speichere alle drei, dann gib sie vom letzten zum ersten aus.",
          ein=[["rot", "grün", "blau"], ["A", "B", "C"]],
          req=[LISTE],
          alt=[c('''
            const woerter = [input("1: "), input("2: "), input("3: ")]
            console.log(woerter.reverse().join(" "))
          ''')],
          falsch=[c('''
            const a = input("1: ")
            const b = input("2: ")
            const c = input("3: ")
            console.log(a, b, c)
          ''')]),
        A("Durchschnitt", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Gib den Durchschnitt mit einer Nachkommastelle aus, hinter dem Wort Schnitt.",
          c('''
            const teile = input("Zahlen: ").split(" ")
            let summe = 0
            for (const teil of teile) {
                summe = summe + Number(teil)
            }
            const schnitt = summe / teile.length
            console.log("Schnitt:", schnitt.toFixed(1))
          '''),
          "Summe geteilt durch die Anzahl. Eine Nachkommastelle bei der Ausgabe.",
          ein=[["1 2 3"], ["5 5"], ["1 2"]],
          req=[LISTE],
          falsch=[c('''
            const teile = input("Zahlen: ").split(" ")
            console.log("Schnitt:", teile.length)
          ''')]),
        A("Über dem Limit", "Das Programm liest zuerst eine Grenze und dann eine Zeile mit ganzen Zahlen ein. Gib aus, wie viele der Zahlen echt größer als die Grenze sind, hinter dem Wort Treffer.",
          c('''
            const grenze = Number(input("Grenze: "))
            const teile = input("Zahlen: ").split(" ")
            let treffer = 0
            for (const teil of teile) {
                if (Number(teil) > grenze) {
                    treffer = treffer + 1
                }
            }
            console.log("Treffer:", treffer)
          '''),
          "Zähle nur die Werte, die über der Grenze liegen. Gleich zählt nicht.",
          ein=[["10", "4 10 12 9"], ["0", "-1 0 3"], ["5", "5 5"]],
          req=[LISTE, IF],
          falsch=[c('''
            const grenze = Number(input("Grenze: "))
            const teile = input("Zahlen: ").split(" ")
            console.log("Treffer:", teile.length)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Index", "Die Position eines Eintrags. Der erste hat den Index 0.", "zahlen[0]"),
]

LESSONS.append(lektion(
    "l12", "Arrays verändern und Texte zerlegen", 2,
    "Listen wachsen, schrumpfen und entstehen oft aus einem Text.",
    """
## Anhängen und wegnehmen
```
const werte = ["a"]
werte.push("b")
const letztes = werte.pop()
```
`push` hängt hinten an. `pop` nimmt den letzten Eintrag weg und liefert ihn.

`werte[1] = "neu"` ersetzt den Eintrag an dieser Stelle.

## Texte
```
"rot grün".split(" ")
["rot", "grün"].join(", ")
```
`split` zerlegt einen Text. `join` baut aus Einträgen wieder einen Text.
""",
    'const werte = ["a"]\nwerte.push("b")\nwerte.push("c")\nconsole.log(werte.join(" "))\nconsole.log(werte.pop())\nconsole.log(werte.join(" "))\n',
    "push hängt an, pop nimmt das letzte Element weg. split und join übersetzen zwischen Text und Liste.",
    [
        Q("Wohin hängt push einen Wert?", ["ganz nach vorn", "ans Ende", "in die Mitte", "er ersetzt alles"], 1,
          "push verlängert das Array hinten."),
        Q("Was gibt pop zurück?", ["die Länge", "den ersten Eintrag", "den letzten Eintrag, und entfernt ihn", "immer undefined"], 2,
          "pop nimmt hinten etwas weg und liefert es."),
        Q("Was ergibt \"a,b\".split(\",\")?", ["den Text a,b", "ein Array mit a und b", "die Zahl 2", "einen Fehler"], 1,
          "split schneidet am Trennzeichen."),
    ],
    [
        A("Einkauf starten", "Beginne mit einer leeren Liste. Hänge Milch, Brot und Käse an, in dieser Reihenfolge. Gib die Liste in einer Zeile aus, Einträge durch Komma und Leerzeichen getrennt.",
          c('''
            const korb = []
            korb.push("Milch")
            korb.push("Brot")
            korb.push("Käse")
            console.log(korb.join(", "))
          '''),
          "Eine leere Liste hat noch keine Einträge. Danach wird dreimal angehängt.",
          req=[LISTE],
          alt=[c('''
            const korb = ["Milch", "Brot", "Käse"]
            console.log(korb.join(", "))
          ''')],
          falsch=[c('''
            console.log("leer")
          ''')]),
        A("Der letzte geht", "Die Liste enthält Anna, Ben und Clara. Nimm den letzten Namen weg und gib ihn aus. Darunter gib die restlichen Namen durch Leerzeichen getrennt aus.",
          c('''
            const namen = ["Anna", "Ben", "Clara"]
            console.log(namen.pop())
            console.log(namen.join(" "))
          '''),
          "Zuerst den letzten holen und ausgeben, dann den Rest verbinden.",
          req=[LISTE],
          falsch=[c('''
            const namen = ["Anna", "Ben", "Clara"]
            console.log(namen[0])
            console.log(namen.join(" "))
          ''')]),
        A("Wörter zählen", "Das Programm liest einen Satz ein. Wörter sind durch einzelne Leerzeichen getrennt. Gib die Anzahl der Wörter hinter dem Wort Wörter aus.",
          c('''
            const satz = input("Satz: ")
            const woerter = satz.split(" ")
            console.log("Wörter:", woerter.length)
          '''),
          "Zerlege am Leerzeichen. Die Länge der Liste ist die Anzahl.",
          ein=[["Die Katze schläft"], ["Hallo"], ["rot grün blau gelb"]],
          req=[LISTE],
          falsch=[c('''
            const satz = input("Satz: ")
            console.log("Wörter:", satz.length)
          ''')]),
        A("Mit Strichen", "Das Programm liest drei Wörter ein, jedes in einer Zeile. Gib sie in einer Zeile aus, verbunden durch Leerzeichen, Strich, Leerzeichen.",
          c('''
            const woerter = [input("1: "), input("2: "), input("3: ")]
            console.log(woerter.join(" - "))
          '''),
          "Sammle die drei Wörter und verbinde sie mit dem gewünschten Zwischenstück.",
          ein=[["rot", "grün", "blau"], ["A", "B", "C"]],
          req=[LISTE],
          alt=[c('''
            const a = input("1: ")
            const b = input("2: ")
            const c = input("3: ")
            console.log(a + " - " + b + " - " + c)
          ''')],
          falsch=[c('''
            const a = input("1: ")
            const b = input("2: ")
            const c = input("3: ")
            console.log(a, b, c)
          ''')]),
        A("Mitte tauschen", "Die Liste enthält 10, 20 und 30. Ersetze die mittlere Zahl durch 99. Gib die drei Zahlen in einer Zeile aus, durch Leerzeichen getrennt.",
          c('''
            const zahlen = [10, 20, 30]
            zahlen[1] = 99
            console.log(zahlen.join(" "))
          '''),
          "Die Mitte hat den Index 1. Danach die Liste zu einer Zeile machen.",
          req=[LISTE, OHNE("10 99 30")],
          falsch=[c('''
            console.log("10 20 30")
          ''')]),
        A("Kommaliste", "Das Programm liest eine Zeile ein, in der Namen durch Kommas ohne Leerzeichen getrennt sind, zum Beispiel Ana,Ben,Cem. Gib jeden Namen in einer eigenen Zeile aus.",
          c('''
            const namen = input("Namen: ").split(",")
            for (const name of namen) {
                console.log(name)
            }
          '''),
          "Das Trennzeichen ist das Komma, nicht das Leerzeichen.",
          ein=[["Ana,Ben,Cem"], ["Nur"]],
          req=[LISTE, FOR],
          falsch=[c('''
            const zeile = input("Namen: ")
            console.log(zeile)
          ''')]),
        A("Nur Positive", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Gib nur die Zahlen aus, die größer als 0 sind, in einer Zeile, durch Leerzeichen getrennt. Die Reihenfolge bleibt. Gibt es keine, bleibt die Zeile leer? Nein: gib in dem Fall die Zeile keine aus.",
          c('''
            const teile = input("Zahlen: ").split(" ")
            const gut = []
            for (const teil of teile) {
                const z = Number(teil)
                if (z > 0) {
                    gut.push(z)
                }
            }
            if (gut.length === 0) {
                console.log("keine")
            } else {
                console.log(gut.join(" "))
            }
          '''),
          "Sammle die passenden Zahlen in einer neuen Liste.",
          ein=[["3 -1 4 0 8"], ["-2 -5"], ["7"]],
          req=[LISTE, IF],
          falsch=[c('''
            const teile = input("Zahlen: ").split(" ")
            console.log(teile.join(" "))
          ''')]),
        A("Wörter umdrehen", "Das Programm liest einen Satz ein. Die Wörter sind durch einzelne Leerzeichen getrennt. Gib den Satz mit umgekehrter Wortreihenfolge aus, wieder mit einzelnen Leerzeichen.",
          c('''
            const woerter = input("Satz: ").split(" ")
            console.log(woerter.reverse().join(" "))
          '''),
          "Zerlegen, die Reihenfolge umdrehen, wieder verbinden.",
          ein=[["die katze schläft"], ["hallo"], ["eins zwei"]],
          req=[LISTE],
          alt=[c('''
            const woerter = input("Satz: ").split(" ")
            const rueck = []
            for (let i = woerter.length - 1; i >= 0; i = i - 1) {
                rueck.push(woerter[i])
            }
            console.log(rueck.join(" "))
          ''')],
          falsch=[c('''
            const satz = input("Satz: ")
            console.log(satz)
          ''')]),
    ]))

GLOSSARY += [
    begriff("push", "Hängt einen Wert ans Ende eines Arrays.", 'werte.push("b")'),
    begriff("pop", "Entfernt den letzten Eintrag und gibt ihn zurück.", "werte.pop()"),
    begriff("split", "Zerlegt einen Text an einem Trennzeichen in ein Array.", '"a,b".split(",")'),
    begriff("join", "Baut aus einem Array einen Text, mit einem Trennstück dazwischen.", '["a", "b"].join(", ")'),
]
