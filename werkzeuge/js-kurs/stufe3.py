# Stufe 3 – Daten und Funktionen (l13–l21), JavaScript
from baukasten import A, Q, R, OHNE, FOR, DEF, RUECKGABE, DICT, TRY, COMPREHENSION, IMPORT, DATEI, c, lektion, begriff

LESSONS = []
GLOSSARY = []

ZUFALL = [R(r"Math\.random", "Die Zahl soll vom Zufall kommen, nicht als feste Zahl im Code stehen.")]

LESSONS.append(lektion(
    "l13", "Objekte", 3,
    "Zusammengehörige Angaben bekommen einen gemeinsamen Namen und Felder.",
    """
## Felder
```
const person = { name: "Lena", alter: 31 }
console.log(person.name)
person.alter = 32
```
In den geschweiften Klammern stehen Paare aus Name und Wert. `person.name` liest das Feld. Dieselbe Schreibweise setzt einen neuen Wert.

Mehrere Objekte passen in ein Array: `[{ name: "Lena" }, { name: "Tom" }]`.
""",
    'const person = { name: "Lena", alter: 31 }\nconsole.log(person.name)\nconsole.log(person.alter)\nperson.stadt = "Köln"\nconsole.log(person.stadt)\n',
    "Feldnamen ohne Anführungszeichen, Werte daneben. Gelesen wird mit dem Punkt.",
    [
        Q("Wie liest du das Feld name?", ["person(name)", "person.name", "name.person", "person[name] ohne Anführungszeichen immer"], 1,
          "Der Punkt holt das Feld am Objekt."),
        Q("Was steht links vom Doppelpunkt?", ["der Wert", "der Feldname", "eine Schleife", "der Vergleich"], 1,
          "Links der Name, rechts der Wert."),
        Q("Kann ein Array Objekte enthalten?", ["nein", "ja", "nur Zahlen", "nur einen Eintrag"], 1,
          "Jeder Eintrag darf ein Objekt sein."),
    ],
    [
        A("Steckbrief", "Leg eine Person mit dem Namen Lena und dem Alter 31 ab. Gib den Namen aus, darunter das Alter.",
          c('''
            const person = { name: "Lena", alter: 31 }
            console.log(person.name)
            console.log(person.alter)
          '''),
          "Beide Angaben gehören in dasselbe Objekt. Danach jedes Feld einzeln ausgeben.",
          req=[DICT],
          alt=[c('''
            const person = { alter: 31, name: "Lena" }
            console.log(person.name)
            console.log(person.alter)
          ''')],
          falsch=[c('''
            console.log("Lena")
            console.log(30)
          ''')]),
        A("Wohnt in", "Das Programm liest einen Namen und eine Stadt ein. Gib eine Zeile aus: der Name, das Wort wohnt, das Wort in, die Stadt.",
          c('''
            const person = { name: input("Name: "), stadt: input("Stadt: ") }
            console.log(person.name, "wohnt in", person.stadt)
          '''),
          "Speichere beide Eingaben als Felder und setze den Satz daraus zusammen.",
          ein=[["Lena", "Köln"], ["Tom", "Rom"]],
          req=[DICT],
          falsch=[c('''
            const name = input("Name: ")
            const stadt = input("Stadt: ")
            console.log(name, "kommt aus", stadt)
          ''')]),
        A("Punktestand", "Eine Spielerin heißt Mia und hat 10 Punkte. Gib den Stand aus. Addiere 5 Punkte und gib den Stand noch einmal aus, jedes Mal in der Form Mia: und die Zahl.",
          c('''
            const spiel = { name: "Mia", punkte: 10 }
            console.log(spiel.name + ":", spiel.punkte)
            spiel.punkte = spiel.punkte + 5
            console.log(spiel.name + ":", spiel.punkte)
          '''),
          "Das Feld darf einen neuen Wert bekommen. Der Name bleibt.",
          req=[DICT, OHNE("15")],
          falsch=[c('''
            console.log("Mia:", 10)
            console.log("Mia:", 10)
          ''')]),
        A("Adresse", "Eine Person heißt Ali. Darin steckt eine Adresse mit der Stadt Bern und der Straße Markt 1. Gib nur die Stadt aus, darunter die Straße.",
          c('''
            const person = { name: "Ali", adresse: { stadt: "Bern", strasse: "Markt 1" } }
            console.log(person.adresse.stadt)
            console.log(person.adresse.strasse)
          '''),
          "Ein Feld darf selbst wieder Felder haben. Zwei Punkte führen hinein.",
          req=[DICT],
          falsch=[c('''
            console.log("Ali")
          ''')]),
        A("Alle Namen", "Im Programm stehen drei Personen: Lena, Tom und Ida. Gib jeden Namen in einer eigenen Zeile aus.",
          c('''
            const leute = [{ name: "Lena" }, { name: "Tom" }, { name: "Ida" }]
            for (const person of leute) {
                console.log(person.name)
            }
          '''),
          "Eine Liste von Objekten. Von jedem brauchst du nur das Namensfeld.",
          req=[DICT],
          alt=[c('''
            const leute = [{ name: "Lena" }, { name: "Tom" }, { name: "Ida" }]
            for (let i = 0; i < leute.length; i = i + 1) {
                console.log(leute[i].name)
            }
          ''')],
          falsch=[c('''
            console.log("niemand")
          ''')]),
        A("Gesucht", "Im Programm stehen Lena mit 31 und Tom mit 12. Das Programm liest einen Namen ein. Gibt es die Person, gib gefunden und das Alter aus. Sonst fehlt.",
          c('''
            const leute = [{ name: "Lena", alter: 31 }, { name: "Tom", alter: 12 }]
            const gesucht = input("Name: ")
            let alter = null
            for (const person of leute) {
                if (person.name === gesucht) {
                    alter = person.alter
                }
            }
            if (alter === null) {
                console.log("fehlt")
            } else {
                console.log("gefunden:", alter)
            }
          '''),
          "Geh die Personen durch und merk dir das Alter, wenn der Name passt.",
          ein=[["Lena"], ["Tom"], ["Ida"]],
          req=[DICT, FOR],
          falsch=[c('''
            const gesucht = input("Name: ")
            console.log("gefunden:", 0)
          ''')]),
        A("Volljährig", "Im Programm stehen vier Personen mit Altern 31, 12, 18 und 7. Gib aus, wie viele mindestens 18 sind, hinter dem Wort Anzahl.",
          c('''
            const leute = [
                { name: "Lena", alter: 31 },
                { name: "Tom", alter: 12 },
                { name: "Ida", alter: 18 },
                { name: "Kai", alter: 7 },
            ]
            let anzahl = 0
            for (const person of leute) {
                if (person.alter >= 18) {
                    anzahl = anzahl + 1
                }
            }
            console.log("Anzahl:", anzahl)
          '''),
          "Zähle die Personen, deren Alter die Grenze erreicht.",
          req=[DICT, OHNE("2")],
          falsch=[c('''
            console.log("Anzahl:", 4)
          ''')]),
        A("Kasse", "Im Programm stehen drei Posten: Brot kostet 2, Milch kostet 1.5, Käse kostet 3. Gib die Summe mit zwei Nachkommastellen aus, hinter dem Wort Summe.",
          c('''
            const posten = [
                { name: "Brot", preis: 2 },
                { name: "Milch", preis: 1.5 },
                { name: "Käse", preis: 3 },
            ]
            let summe = 0
            for (const p of posten) {
                summe = summe + p.preis
            }
            console.log("Summe:", summe.toFixed(2))
          '''),
          "Addiere nur das Preisfeld. Zwei Stellen nach dem Punkt bei der Ausgabe.",
          req=[DICT, OHNE("6.50")],
          falsch=[c('''
            console.log("Summe:", "0.00")
          ''')]),
    ]))

GLOSSARY += [
    begriff("Objekt", "Ein Wert mit benannten Feldern, geschrieben in geschweiften Klammern.", '{ name: "Lena" }'),
    begriff("Eigenschaft", "Ein Feld eines Objekts. Du erreichst es mit dem Punkt.", "person.name"),
]

LESSONS.append(lektion(
    "l14", "Eigene Funktionen", 3,
    "Was du mehr als einmal brauchst, bekommt einen Namen und Klammern.",
    """
## Definieren und aufrufen
```
function hallo(name) {
    console.log("Hallo", name)
}
hallo("Lena")
```
`name` ist der Parameter. Beim Aufruf steht der konkrete Wert in den Klammern. Die Zeilen im Block laufen bei jedem Aufruf neu.

Eine Funktion darf mehrere Parameter haben: `function addiere(a, b)`.
""",
    'function hallo(name) {\n    console.log("Hallo", name)\n}\nhallo("Lena")\nhallo("Tom")\n',
    "Erst die Funktion, dann der Aufruf mit einem konkreten Wert.",
    [
        Q("Was steht beim Aufruf in den Klammern?", ["der Funktionsname", "der konkrete Wert für den Parameter", "immer eine Zahl", "nichts, sonst gibt es einen Fehler"], 1,
          "Der Parameter bekommt genau diesen Wert."),
        Q("Wann laufen die Zeilen im Block?", ["beim Definieren sofort", "bei jedem Aufruf", "nur einmal im Programm", "nie"], 1,
          "Die Definition allein gibt noch nichts aus."),
        Q("Wie viele Parameter darf eine Funktion haben?", ["genau einen", "keinen oder mehrere", "höchstens zwei", "nur Zahlen"], 1,
          "Die Liste in den Klammern kann leer sein oder mehrere Namen enthalten."),
    ],
    [
        A("Zweimal hallo", "Schreib eine Begrüßung, die einen Namen entgegennimmt und Hallo und den Namen ausgibt. Begrüße Lena und danach Tom.",
          c('''
            function hallo(name) {
                console.log("Hallo", name)
            }
            hallo("Lena")
            hallo("Tom")
          '''),
          "Der Name ist der Parameter. Zwei Aufrufe, zwei Zeilen.",
          req=[DEF],
          alt=[c('''
            const hallo = (name) => {
                console.log("Hallo", name)
            }
            hallo("Lena")
            hallo("Tom")
          ''')],
          falsch=[c('''
            console.log("Hallo Lena und Tom")
          ''')]),
        A("Linie", "Schreib einen Baustein, der eine Anzahl entgegennimmt und so viele Sterne in einer Zeile ausgibt. Ruf ihn für 3 und für 6 auf.",
          c('''
            function linie(n) {
                console.log("*".repeat(n))
            }
            linie(3)
            linie(6)
          '''),
          "Die Anzahl bestimmt, wie oft das Zeichen wiederholt wird.",
          req=[DEF],
          falsch=[c('''
            console.log("***")
            console.log("***")
          ''')]),
        A("Beide Zahlen", "Schreib einen Baustein, der zwei Zahlen ausgibt, in der Form a und b und Summe und das Ergebnis. Ruf ihn mit 2 und 5 auf, danach mit 10 und 1.",
          c('''
            function zeige(a, b) {
                console.log(a, "und", b, "Summe", a + b)
            }
            zeige(2, 5)
            zeige(10, 1)
          '''),
          "Zwei Parameter. Die Summe wird im Baustein berechnet.",
          req=[DEF],
          falsch=[c('''
            console.log("2 und 5 Summe 8")
            console.log("10 und 1 Summe 11")
          ''')]),
        A("Preiszeile", "Schreib einen Baustein, der Artikelname und Preis ausgibt, in der Form Name kostet Preis Euro. Ruf ihn für Heft und 3 sowie für Stift und 2 auf.",
          c('''
            function preiszeile(name, preis) {
                console.log(name, "kostet", preis, "Euro")
            }
            preiszeile("Heft", 3)
            preiszeile("Stift", 2)
          '''),
          "Text und Zahl sind zwei Parameter.",
          req=[DEF],
          falsch=[c('''
            console.log("Heft kostet 2 Euro")
            console.log("Stift kostet 3 Euro")
          ''')]),
        A("Rahmen", "Schreib einen Baustein, der ein Wort ausgibt, links und rechts mit je einem Ausrufezeichen. Ruf ihn für Hallo und für JS auf.",
          c('''
            function rahmen(wort) {
                console.log("!" + wort + "!")
            }
            rahmen("Hallo")
            rahmen("JS")
          '''),
          "Der Text wird in der Mitte zusammengesetzt.",
          req=[DEF],
          alt=[c('''
            function rahmen(wort) {
                console.log(`!${wort}!`)
            }
            rahmen("Hallo")
            rahmen("JS")
          ''')],
          falsch=[c('''
            console.log("leer")
            console.log("auch")
          ''')]),
        A("Nur Positive melden", "Schreib einen Baustein, der eine Zahl ausgibt, aber nur wenn sie größer als 0 ist. Ruf ihn mit 3, mit -2 und mit 8 auf. Die negative Zahl erzeugt keine Zeile.",
          c('''
            function melde(n) {
                if (n > 0) {
                    console.log(n)
                }
            }
            melde(3)
            melde(-2)
            melde(8)
          '''),
          "Die Ausgabe steht in der Entscheidung. Zwei der drei Aufrufe treffen sie.",
          req=[DEF],
          falsch=[c('''
            console.log(3)
            console.log(-2)
            console.log(8)
          ''')]),
        A("Alle begrüßen", "Die Namen Lena, Tom und Ida stehen im Programm. Ein Baustein gibt Hallo und einen Namen aus. Wende ihn auf jeden Namen an.",
          c('''
            function hallo(name) {
                console.log("Hallo", name)
            }
            const namen = ["Lena", "Tom", "Ida"]
            for (const name of namen) {
                hallo(name)
            }
          '''),
          "Die Wiederholung liefert den Namen, der Baustein gibt ihn aus.",
          req=[DEF, FOR],
          falsch=[c('''
            console.log("Hallo zusammen")
          ''')]),
        A("Kleine Tabelle", "Schreib einen Baustein, der eine Zahl n ausgibt als n und das Doppelte, in einer Zeile. Ruf ihn für 1, 2 und 3 auf.",
          c('''
            function zeile(n) {
                console.log(n, n * 2)
            }
            zeile(1)
            zeile(2)
            zeile(3)
          '''),
          "In der Zeile steht die Zahl und daneben das Doppelte.",
          req=[DEF],
          falsch=[c('''
            console.log(1, 1)
            console.log(2, 2)
            console.log(3, 3)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Parameter", "Name in den Klammern einer Funktion. Beim Aufruf bekommt er einen Wert.", "function hallo(name) { }"),
    begriff("Aufruf", "Funktion mit konkreten Werten in den Klammern. Dabei läuft ihr Block.", 'hallo("Lena")'),
]

LESSONS.append(lektion(
    "l15", "Rückgabewerte", 3,
    "Eine Funktion kann ein Ergebnis zurückgeben, statt es selbst auszugeben.",
    """
## return
```
function doppelt(n) {
    return n * 2
}
console.log(doppelt(4))
```
`return` beendet die Funktion und liefert den Wert an die Stelle des Aufrufs. Danach kann der Aufruf in einer Rechnung oder einer Ausgabe stehen.

Was nach einem `return` im selben Block steht, läuft nicht mehr.
""",
    'function doppelt(n) {\n    return n * 2\n}\nconsole.log(doppelt(4))\nconsole.log(doppelt(4) + 1)\n',
    "return liefert den Wert. Die Ausgabe bleibt beim Aufrufer.",
    [
        Q("Was macht return?", ["gibt den Wert in der Konsole aus", "liefert den Wert an den Aufrufer und beendet die Funktion", "speichert eine Datei", "startet eine Schleife"], 1,
          "Der Aufrufer entscheidet, was mit dem Wert passiert."),
        Q("Was ergibt doppelt(4) + 1, wenn doppelt das Doppelte liefert?", ["8", "9", "5", "41"], 1,
          "Zuerst kommt 8 zurück, dann wird 1 addiert."),
        Q("Darf eine Funktion mehrere return haben?", ["nein", "ja, in verschiedenen Zweigen", "nur bei Texten", "nur ganz am Ende der Datei"], 1,
          "Jeder Zweig kann seinen eigenen Wert liefern. Es läuft nur einer."),
    ],
    [
        A("Doppelt zurück", "Ein Baustein nimmt eine Zahl entgegen und liefert das Doppelte. Das Programm liest eine Zahl ein und gibt nur das Doppelte aus, hinter dem Wort Doppeltes.",
          c('''
            function doppelt(n) {
                return n * 2
            }
            const n = Number(input("Zahl: "))
            console.log("Doppeltes:", doppelt(n))
          '''),
          "Der Baustein gibt den Wert zurück. Ausgegeben wird er eine Ebene höher.",
          ein=[["4"], ["7"], ["0"]],
          req=[DEF, RUECKGABE],
          alt=[c('''
            const doppelt = (n) => {
                return n * 2
            }
            const n = Number(input("Zahl: "))
            console.log("Doppeltes:", doppelt(n))
          ''')],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Doppeltes:", n)
          ''')]),
        A("Die größere zurück", "Ein Baustein liefert die größere von zwei Zahlen. Gleiche Zahlen: liefere diese Zahl. Das Programm liest zwei Zahlen ein und gibt die größere hinter dem Wort Größer aus.",
          c('''
            function groesser(a, b) {
                if (a >= b) {
                    return a
                }
                return b
            }
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Größer:", groesser(a, b))
          '''),
          "In jedem Zweig kommt ein Wert zurück.",
          ein=[["3", "9"], ["9", "3"], ["4", "4"]],
          req=[DEF, RUECKGABE],
          falsch=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Größer:", a + b)
          ''')]),
        A("Voller Name", "Ein Baustein setzt Vorname und Nachname mit einem Leerzeichen zusammen und liefert den Text. Das Programm liest beide ein und gibt das Ergebnis aus.",
          c('''
            function vollerName(vor, nach) {
                return vor + " " + nach
            }
            const vor = input("Vorname: ")
            const nach = input("Nachname: ")
            console.log(vollerName(vor, nach))
          '''),
          "Der zusammengebaute Text ist der Rückgabewert.",
          ein=[["Lena", "Berg"], ["Max", "Mustermann"]],
          req=[DEF, RUECKGABE],
          alt=[c('''
            function vollerName(vor, nach) {
                return `${vor} ${nach}`
            }
            console.log(vollerName(input("Vorname: "), input("Nachname: ")))
          ''')],
          falsch=[c('''
            const vor = input("Vorname: ")
            const nach = input("Nachname: ")
            console.log(vor)
          ''')]),
        A("Gerade liefern", "Ein Baustein liefert true, wenn eine ganze Zahl gerade ist, sonst false. Das Programm liest eine Zahl ein. Bei true gib gerade aus, sonst ungerade, jeweils mit der Zahl davor.",
          c('''
            function gerade(n) {
                return n % 2 === 0
            }
            const n = Number(input("Zahl: "))
            if (gerade(n)) {
                console.log(n, "gerade")
            } else {
                console.log(n, "ungerade")
            }
          '''),
          "Der Baustein antwortet nur mit dem Wahrheitswert. Der Satz entsteht draußen.",
          ein=[["4"], ["7"], ["0"]],
          req=[DEF, RUECKGABE],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log(n, "gerade")
          ''')]),
        A("Summe der Liste", "Ein Baustein bekommt eine Liste von Zahlen und liefert ihre Summe. Im Programm steht 4, 7, 1, 8. Gib die Summe hinter dem Wort Summe aus.",
          c('''
            function summeVon(zahlen) {
                let summe = 0
                for (const z of zahlen) {
                    summe = summe + z
                }
                return summe
            }
            console.log("Summe:", summeVon([4, 7, 1, 8]))
          '''),
          "Die Schleife läuft im Baustein. Zurück kommt eine Zahl.",
          req=[DEF, RUECKGABE, OHNE("20")],
          falsch=[c('''
            console.log("Summe:", 4)
          ''')]),
        A("Mit Steuer", "Ein Baustein bekommt einen Nettopreis und liefert den Bruttopreis mit 19 Prozent Steuer. Das Programm liest einen Preis ein und gibt den Bruttopreis mit zwei Nachkommastellen aus, hinter dem Wort Brutto.",
          c('''
            function brutto(netto) {
                return netto * 1.19
            }
            const netto = Number(input("Netto: "))
            console.log("Brutto:", brutto(netto).toFixed(2))
          '''),
          "19 Prozent dazu heißt: mit 1.19 malnehmen. Gerundet wird bei der Ausgabe.",
          ein=[["10"], ["20"], ["0"]],
          req=[DEF, RUECKGABE],
          falsch=[c('''
            const netto = Number(input("Netto: "))
            console.log("Brutto:", netto.toFixed(2))
          ''')]),
        A("Begrenzen", "Ein Baustein bekommt eine Zahl und liefert sie zurück, aber mindestens 0 und höchstens 10. Darunter wird 0, darüber 10. Das Programm liest eine Zahl ein und gibt das Ergebnis hinter dem Wort Wert aus.",
          c('''
            function begrenzen(n) {
                if (n < 0) {
                    return 0
                }
                if (n > 10) {
                    return 10
                }
                return n
            }
            const n = Number(input("Zahl: "))
            console.log("Wert:", begrenzen(n))
          '''),
          "Drei Wege, jeder liefert eine Zahl.",
          ein=[["-3"], ["4"], ["10"], ["25"]],
          req=[DEF, RUECKGABE],
          alt=[c('''
            function begrenzen(n) {
                return Math.min(10, Math.max(0, n))
            }
            const n = Number(input("Zahl: "))
            console.log("Wert:", begrenzen(n))
          ''')],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Wert:", n)
          ''')]),
        A("Note aus Punkten", "Ein Baustein bekommt Punkte und liefert sehr gut ab 90, gut ab 75, sonst knapp. Das Programm liest Punkte ein und gibt die Note hinter dem Wort Note aus.",
          c('''
            function note(punkte) {
                if (punkte >= 90) {
                    return "sehr gut"
                }
                if (punkte >= 75) {
                    return "gut"
                }
                return "knapp"
            }
            const punkte = Number(input("Punkte: "))
            console.log("Note:", note(punkte))
          '''),
          "Der Baustein liefert den Text. Die Zeile draußen setzt das Wort davor.",
          ein=[["90"], ["75"], ["74"], ["100"]],
          req=[DEF, RUECKGABE],
          falsch=[c('''
            const punkte = Number(input("Punkte: "))
            console.log("Note:", punkte)
          ''')]),
    ]))

GLOSSARY += [
    begriff("return", "Beendet die Funktion und liefert einen Wert an den Aufrufer.", "return n * 2"),
    begriff("Rückgabewert", "Der Wert, den ein Aufruf an seiner Stelle einsetzt.", "doppelt(4)"),
]

LESSONS.append(lektion(
    "l16", "Gültigkeitsbereich", 3,
    "Ein Name gilt nicht überall. Es kommt darauf an, wo er steht.",
    """
## Innen und außen
Ein `let` oder `const` im Block gilt nur in diesem Block. Ein Parameter gilt nur in seiner Funktion.

Draußen angelegte Namen darf die Funktion lesen und, bei `let`, auch ändern.

```
let stand = 0
function plus() {
    stand = stand + 1
    return stand
}
```
Ein `let` innerhalb von `plus` wäre bei jedem Aufruf neu und würde den äußeren Stand nicht anfassen.
""",
    'let stand = 1\nfunction innen() {\n    let stand = 10\n    return stand\n}\nconsole.log(innen())\nconsole.log(stand)\n',
    "Gleicher Name innen verdeckt den äußeren. Der äußere bleibt unverändert.",
    [
        Q("Gilt ein let im Funktionsblock auch draußen?", ["ja", "nein, nur innen", "nur bei Zahlen", "nur nach return"], 1,
          "Der Name endet mit dem Block."),
        Q("Sieht eine Funktion ein let, das draußen vor ihr steht?", ["nein", "ja", "nur const", "nur beim ersten Aufruf"], 1,
          "Äußere Namen sind innen sichtbar."),
        Q("Was passiert, wenn der Parameter so heißt wie ein äußerer Name?", ["ein Fehler", "innen gilt der Parameter", "der äußere wird gelöscht", "beide werden addiert"], 1,
          "Der innere Name verdeckt den äußeren, solange der Block läuft."),
    ],
    [
        A("Zwei Stände", "Draußen steht die Zahl 1 unter dem Namen stand. Ein Baustein legt einen eigenen Stand 10 an und liefert ihn. Gib zuerst das Ergebnis des Bausteins aus, darunter den äußeren Stand.",
          c('''
            let stand = 1
            function innen() {
                let stand = 10
                return stand
            }
            console.log(innen())
            console.log(stand)
          '''),
          "Der innere Name verdeckt den äußeren nur im Baustein.",
          req=[DEF, RUECKGABE],
          alt=[c('''
            let stand = 1
            const innen = () => {
                let stand = 10
                return stand
            }
            console.log(innen())
            console.log(stand)
          ''')],
          falsch=[c('''
            let stand = 1
            console.log(10)
            console.log(10)
          ''')]),
        A("Faktor von außen", "Draußen steht der Faktor 3. Ein Baustein nimmt eine Zahl entgegen, malnimmt sie mit diesem Faktor und liefert das Ergebnis. Das Programm liest eine Zahl ein und gibt das Ergebnis hinter dem Wort Ergebnis aus.",
          c('''
            const faktor = 3
            function mal(n) {
                return n * faktor
            }
            const n = Number(input("Zahl: "))
            console.log("Ergebnis:", mal(n))
          '''),
          "Der Baustein liest den Faktor von draußen, er legt ihn nicht neu an.",
          ein=[["4"], ["1"], ["0"]],
          req=[DEF, RUECKGABE],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Ergebnis:", n)
          ''')]),
        A("Name verdeckt", "Draußen heißt die Person Lena. Ein Baustein nimmt einen Namen entgegen und gibt Hallo und diesen Namen aus. Ruf ihn mit Tom auf. Danach gib den äußeren Namen aus.",
          c('''
            const name = "Lena"
            function hallo(name) {
                console.log("Hallo", name)
            }
            hallo("Tom")
            console.log(name)
          '''),
          "Beim Aufruf gilt der mitgegebene Name. Danach wieder der äußere.",
          req=[DEF],
          falsch=[c('''
            console.log("Hallo", "Lena")
            console.log("Lena")
          ''')]),
        A("Block", "Gib zuerst drinnen aus, und das nur innerhalb eines Blocks. Danach, außerhalb, gib draußen aus. Beide Wörter liegen unter demselben Namen, aber an verschiedenen Stellen.",
          c('''
            let ort = "draußen"
            {
                let ort = "drinnen"
                console.log(ort)
            }
            console.log(ort)
          '''),
          "Der Block bekommt ein eigenes let. Das äußere bleibt.",
          req=[R(r"\{[\s\S]*\blet\b", "Leg den inneren Namen in einem eigenen Block an.")],
          falsch=[c('''
            console.log("oben")
            console.log("unten")
          ''')]),
        A("Jedes Mal neu", "Ein Baustein legt einen Zähler bei 0 an, erhöht ihn um 1 und liefert ihn. Ruf ihn zweimal auf und gib beide Ergebnisse aus. Weil der Zähler innen neu entsteht, ist beides 1.",
          c('''
            function eins() {
                let n = 0
                n = n + 1
                return n
            }
            console.log(eins())
            console.log(eins())
          '''),
          "Ein let im Baustein startet bei jedem Aufruf wieder.",
          req=[DEF, RUECKGABE],
          falsch=[c('''
            let n = 0
            n = n + 1
            console.log(n)
            n = n + 1
            console.log(n)
          ''')]),
        A("Gemeinsamer Zähler", "Der Zähler steht draußen bei 0. Ein Baustein erhöht ihn um 1 und liefert den neuen Stand. Ruf ihn zweimal auf und gib beide Stände aus.",
          c('''
            let n = 0
            function plus() {
                n = n + 1
                return n
            }
            console.log(plus())
            console.log(plus())
          '''),
          "Diesmal liegt der Zähler außerhalb. Der Baustein ändert denselben Namen.",
          req=[DEF, RUECKGABE],
          alt=[c('''
            let n = 0
            const plus = () => {
                n = n + 1
                return n
            }
            console.log(plus())
            console.log(plus())
          ''')],
          falsch=[c('''
            console.log(0)
            console.log(0)
          ''')]),
        A("Letzter Zählerstand", "Zähle mit einer Wiederholung von 1 bis 4. Der Zähler der Wiederholung soll draußen nicht der ausgegebene Name sein. Merk dir jeden Durchlauf in einem äußeren Namen und gib am Ende nur diesen letzten Stand aus.",
          c('''
            let letzte = 0
            for (let i = 1; i <= 4; i = i + 1) {
                letzte = i
            }
            console.log(letzte)
          '''),
          "Der Name der Wiederholung bleibt in der Wiederholung. Ein anderer Name draußen merkt sich den Wert.",
          req=[FOR],
          falsch=[c('''
            console.log(0)
          ''')]),
        A("Zwei Zähler", "Zwei Bausteine haben jeweils einen eigenen äußeren Zähler, beide starten bei 0. Der erste wird zweimal aufgerufen, der zweite einmal. Gib nach allen Aufrufen beide Stände aus, zuerst den ersten.",
          c('''
            let a = 0
            let b = 0
            function plusA() {
                a = a + 1
                return a
            }
            function plusB() {
                b = b + 1
                return b
            }
            plusA()
            plusA()
            plusB()
            console.log(a)
            console.log(b)
          '''),
          "Zwei Namen, zwei Bausteine. Sie erhöhen nicht denselben Zähler.",
          req=[DEF],
          falsch=[c('''
            console.log(3)
            console.log(3)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Gültigkeitsbereich", "Der Abschnitt, in dem ein Name sichtbar ist. Ein let im Block gilt nur dort.", "let stand = 10"),
]

LESSONS.append(lektion(
    "l17", "Fehler abfangen", 3,
    "Ein Fehler muss das Programm nicht beenden. Du kannst ihn auffangen und selbst antworten.",
    """
## try und catch
```
try {
    const n = Number(text)
    if (Number.isNaN(n)) {
        throw new Error("keine Zahl")
    }
    console.log(n)
} catch (e) {
    console.log("ungültig")
}
```
`throw` bricht den `try`-Block ab. `catch` läuft dann statt des Absturzes. Eine Division durch 0 wirft in JavaScript keinen Fehler, sie ergibt `Infinity`. Wenn 0 verboten sein soll, wirf den Fehler selbst.

`Number("abc")` ist `NaN`. `Number.isNaN` erkennt genau das.
""",
    'try {\n    const n = Number("abc")\n    if (Number.isNaN(n)) {\n        throw new Error("keine Zahl")\n    }\n    console.log(n)\n} catch (e) {\n    console.log("ungültig")\n}\n',
    "throw springt zum catch. Durch 0 teilen wirft von allein nichts.",
    [
        Q("Wann läuft catch?", ["immer", "nur wenn im try ein Fehler geworfen wurde", "nur bei Texten", "vor try"], 1,
          "Ohne Fehler wird catch übersprungen."),
        Q("Was ergibt 1 / 0 in JavaScript?", ["einen Fehler", "Infinity", "0", "null"], 1,
          "Es gibt keinen automatischen Fehler. Das Ergebnis ist Infinity."),
        Q("Was ist Number(\"abc\")?", ["0", "abc", "NaN", "undefined"], 2,
          "Der Text ist keine Zahl. Number.isNaN erkennt das."),
    ],
    [
        A("Doppeltes oder ungültig", "Das Programm liest eine Zeile ein. Ist sie keine Zahl, gib ungültig aus. Sonst gib das Doppelte hinter dem Wort Doppeltes aus. Ein Fehler soll aufgefangen werden.",
          c('''
            const text = input("Zahl: ")
            try {
                const n = Number(text)
                if (Number.isNaN(n)) {
                    throw new Error("keine Zahl")
                }
                console.log("Doppeltes:", n * 2)
            } catch (e) {
                console.log("ungültig")
            }
          '''),
          "Wirf selbst, wenn NaN herauskommt. catch schreibt die Ersatzzeile.",
          ein=[["6"], ["abc"], ["1.5"]],
          req=[TRY],
          alt=[c('''
            const text = input("Zahl: ")
            const n = Number(text)
            if (Number.isNaN(n)) {
                try {
                    throw new Error("keine Zahl")
                } catch (e) {
                    console.log("ungültig")
                }
            } else {
                console.log("Doppeltes:", n * 2)
            }
          ''')],
          falsch=[c('''
            const text = input("Zahl: ")
            console.log("Doppeltes:", Number(text) * 2)
          ''')]),
        A("Nicht durch null", "Ein Baustein teilt die erste Zahl durch die zweite und liefert das Ergebnis. Ist die zweite 0, wirft er einen Fehler. Das Programm liest beide Zahlen ein. Im Fehlerfall gib nicht teilbar aus, sonst das Ergebnis hinter dem Wort Ergebnis.",
          c('''
            function teile(a, b) {
                if (b === 0) {
                    throw new Error("durch null")
                }
                return a / b
            }
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            try {
                console.log("Ergebnis:", teile(a, b))
            } catch (e) {
                console.log("nicht teilbar")
            }
          '''),
          "Die 0 ist kein automatischer Fehler. Der Baustein wirft ihn selbst.",
          ein=[["10", "2"], ["9", "2"], ["5", "0"]],
          req=[TRY, DEF],
          falsch=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Ergebnis:", a / b)
          ''')]),
        A("Leerer Text", "Das Programm liest eine Zeile ein. Lautet sie genau leer, gib kein Text aus. Sonst gib die Länge hinter dem Wort Länge aus. Der Fall leer soll über einen aufgefangenen Fehler laufen.",
          c('''
            const text = input("Text: ")
            try {
                const wert = text === "leer" ? null : text
                console.log("Länge:", wert.length)
            } catch (e) {
                console.log("kein Text")
            }
          '''),
          "Ein leerer Wert hat keine Länge. Der Zugriff wirft, catch antwortet.",
          ein=[["Hallo"], ["leer"], ["ab"]],
          req=[TRY],
          alt=[c('''
            const text = input("Text: ")
            try {
                if (text === "leer") {
                    throw new Error("leer")
                }
                console.log("Länge:", text.length)
            } catch (e) {
                console.log("kein Text")
            }
          ''')],
          falsch=[c('''
            const text = input("Text: ")
            console.log("Länge:", text.length)
          ''')]),
        A("Alter prüfen", "Das Programm liest eine ganze Zahl ein. Nur 0 bis 120 sind erlaubt. Sonst wirf einen Fehler und gib ungültig aus. Bei einem erlaubten Alter gib Alter und die Zahl aus.",
          c('''
            const alter = Number(input("Alter: "))
            try {
                if (Number.isNaN(alter) || alter < 0 || alter > 120) {
                    throw new Error("ausserhalb")
                }
                console.log("Alter:", alter)
            } catch (e) {
                console.log("ungültig")
            }
          '''),
          "Die Grenzen prüfst du selbst und wirfst dann.",
          ein=[["30"], ["0"], ["120"], ["121"], ["-1"]],
          req=[TRY],
          falsch=[c('''
            const alter = Number(input("Alter: "))
            console.log("Alter:", alter)
          ''')]),
        A("Zwei Zeilen, ein Fehler", "Das Programm liest zwei Zeilen ein. Beide sollen Zahlen sein. Sind beide gültig, gib die Summe hinter dem Wort Summe aus. Sonst gib ungültig aus und keine Summe.",
          c('''
            const a = input("a: ")
            const b = input("b: ")
            try {
                const x = Number(a)
                const y = Number(b)
                if (Number.isNaN(x) || Number.isNaN(y)) {
                    throw new Error("keine Zahl")
                }
                console.log("Summe:", x + y)
            } catch (e) {
                console.log("ungültig")
            }
          '''),
          "Ein Wurf reicht, damit die Summe nicht mehr ausgegeben wird.",
          ein=[["2", "5"], ["a", "5"], ["2", "b"]],
          req=[TRY],
          falsch=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Summe:", a + b)
          ''')]),
        A("Sicherer Zugriff", "Im Programm steht eine Person mit dem Namen Lena, aber ohne Alter. Lies das Alter so, dass ein Fehler entsteht, und fang ihn ab. Gib fehlt aus. Lege danach das Alter 31 an und gib es hinter dem Wort Alter aus, diesmal ohne Fehler.",
          c('''
            const person = { name: "Lena" }
            try {
                console.log(person.profil.alter)
            } catch (e) {
                console.log("fehlt")
            }
            person.alter = 31
            console.log("Alter:", person.alter)
          '''),
          "Ein Feld, das es nicht gibt, ist undefined. Ein Schritt weiter darauf wirft.",
          req=[TRY, DICT],
          falsch=[c('''
            console.log("Lena")
            console.log("Alter:", 0)
          ''')]),
        A("Mehrere Werte", "Das Programm liest drei Zeilen ein. Gib für jede Zeile eine eigene Ergebniszeile aus: bei einer Zahl das Doppelte hinter ok, sonst schlecht. Ein Fehler bei einer Zeile soll die anderen nicht verschlucken.",
          c('''
            function pruefe(text) {
                try {
                    const n = Number(text)
                    if (Number.isNaN(n)) {
                        throw new Error("keine Zahl")
                    }
                    console.log("ok", n * 2)
                } catch (e) {
                    console.log("schlecht")
                }
            }
            pruefe(input("1: "))
            pruefe(input("2: "))
            pruefe(input("3: "))
          '''),
          "Der Schutz sitzt im Baustein. Jeder Aufruf hat seinen eigenen Versuch.",
          ein=[["4", "a", "3"], ["x", "y", "z"]],
          req=[TRY, DEF],
          falsch=[c('''
            console.log("schlecht")
          ''')]),
        A("Rest nur bei Zahl", "Das Programm liest eine Zeile ein. Ist es eine ganze Zahl ohne Punkt, gib den Rest beim Teilen durch 2 hinter dem Wort Rest aus. Sonst gib ungültig aus. Wirf bei einem Punkt, einem leeren Text oder NaN.",
          c('''
            const text = input("Zahl: ")
            try {
                if (text === "" || text.includes(".")) {
                    throw new Error("keine ganze Zahl")
                }
                const n = Number(text)
                if (Number.isNaN(n)) {
                    throw new Error("keine Zahl")
                }
                console.log("Rest:", n % 2)
            } catch (e) {
                console.log("ungültig")
            }
          '''),
          "Ein Punkt im Text ist hier verboten. Den Fehler wirfst du, bevor du rechnest.",
          ein=[["7"], ["4"], ["1.5"], ["abc"]],
          req=[TRY],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Rest:", n % 2)
          ''')]),
    ]))

GLOSSARY += [
    begriff("try", "Block, in dem Fehler aufgefangen werden können.", "try { } catch (e) { }"),
    begriff("catch", "Läuft, wenn im try ein Fehler geworfen wurde.", "catch (e) { }"),
    begriff("throw", "Wirft einen Fehler und springt zum passenden catch.", 'throw new Error("keine Zahl")'),
    begriff("NaN", "Not a Number. Number eines untauglichen Textes. Erkannt mit Number.isNaN.", 'Number.isNaN(Number("abc"))'),
]

LESSONS.append(lektion(
    "l18", "Math und Zufall", 3,
    "Für Wurzeln, Grenzen und Würfel gibt es Math. Der Zufall in JSLab ist fest verdrahtet.",
    """
## Math
- `Math.abs(n)` macht die Zahl positiv
- `Math.max(a, b)` und `Math.min(a, b)` wählen
- `Math.sqrt(n)` zieht die Wurzel
- `Math.floor` schneidet Richtung unten, `Math.ceil` Richtung oben
- `Math.PI` ist die Kreiszahl

## Zufall
`Math.random()` liefert eine Zahl von 0 bis knapp unter 1. JSLab startet diese Folge **immer gleich**. Es gibt keinen eigenen Startwert, den du setzen kannst. Dieselbe Anzahl Aufrufe ergibt immer dieselben Zahlen.

Ein Würfel von 1 bis 6:
```
Math.floor(Math.random() * 6) + 1
```
Der erste solche Wurf ist in JSLab 4, der zweite 1.
""",
    'console.log(Math.abs(-7))\nconsole.log(Math.max(3, 9))\nconsole.log(Math.sqrt(144))\nconsole.log(Math.floor(Math.random() * 6) + 1)\nconsole.log(Math.floor(Math.random() * 6) + 1)\n',
    "JSLab zieht Math.random immer in derselben Folge. Der erste Würfel ist 4.",
    [
        Q("Was ist Math.abs(-7)?", ["-7", "7", "0", "49"], 1, "abs entfernt das Vorzeichen."),
        Q("Warum ist ein Würfel in JSLab beim nächsten Start wieder gleich?", ["Zufall ist kaputt", "die Folge startet immer am selben Punkt", "Würfel sind verboten", "Math gibt es nicht"], 1,
          "Dieselbe Anzahl Aufrufe, dieselben Zahlen."),
        Q("Was liefert Math.floor(1.9)?", ["2", "1", "1.9", "0"], 1, "floor schneidet die Nachkommastellen ab."),
    ],
    [
        A("Kreiszahl", "Gib die Kreiszahl mit vier Nachkommastellen aus, hinter dem Wort Pi.",
          c('''
            console.log("Pi:", Math.PI.toFixed(4))
          '''),
          "Die Kreiszahl liegt unter Math. Vier Stellen bei der Ausgabe.",
          req=[OHNE("3.1416")],
          falsch=[c('''
            console.log("Pi:", "3")
          ''')]),
        A("Abstand", "Das Programm liest eine Zahl ein, die negativ sein darf. Gib den Abstand zu 0 aus, also den positiven Wert, hinter dem Wort Abstand.",
          c('''
            const n = Number(input("Zahl: "))
            console.log("Abstand:", Math.abs(n))
          '''),
          "Es gibt einen fertigen Schritt, der das Vorzeichen entfernt.",
          ein=[["-7"], ["4"], ["0"]],
          req=[R(r"Math\.abs", "Nimm den Abstand zur Null.")],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Abstand:", n)
          ''')]),
        A("Maximum von zweien", "Das Programm liest zwei Zahlen ein und gibt die größere hinter dem Wort Maximum aus. Bei Gleichstand diese Zahl.",
          c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Maximum:", Math.max(a, b))
          '''),
          "Math kann die größere von zwei Zahlen liefern.",
          ein=[["3", "9"], ["9", "3"], ["4", "4"]],
          req=[R(r"Math\.max", "Lass die größere Zahl heraussuchen.")],
          alt=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Maximum:", Math.max(b, a))
          ''')],
          falsch=[c('''
            const a = Number(input("a: "))
            const b = Number(input("b: "))
            console.log("Maximum:", a)
          ''')]),
        A("Kleinste aus der Zeile", "Das Programm liest eine Zeile mit Zahlen ein und gibt die kleinste hinter dem Wort Minimum aus.",
          c('''
            const zahlen = input("Zahlen: ").split(" ").map(t => Number(t))
            console.log("Minimum:", Math.min(...zahlen))
          '''),
          "Verwandle die Teile in Zahlen und such die kleinste.",
          ein=[["4 9 2"], ["5"], ["-2 -8 -1"]],
          req=[R(r"Math\.min", "Lass die kleinste Zahl heraussuchen.")],
          falsch=[c('''
            const teile = input("Zahlen: ").split(" ")
            console.log("Minimum:", teile[0])
          ''')]),
        A("Wurzel", "Das Programm liest eine Zahl ein, deren Wurzel glatt aufgeht, und gibt die Wurzel hinter dem Wort Wurzel aus.",
          c('''
            const n = Number(input("Zahl: "))
            console.log("Wurzel:", Math.sqrt(n))
          '''),
          "Die Wurzel liegt unter Math.",
          ein=[["144"], ["9"], ["1"]],
          req=[R(r"Math\.sqrt", "Zieh die Wurzel.")],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Wurzel:", n)
          ''')]),
        A("Abrunden und aufrunden", "Das Programm liest eine Zahl mit Nachkommastellen ein. Gib zuerst den nach unten geschnittenen Wert hinter dem Wort Unten aus, darunter den nach oben gerundeten hinter dem Wort Oben.",
          c('''
            const n = Number(input("Zahl: "))
            console.log("Unten:", Math.floor(n))
            console.log("Oben:", Math.ceil(n))
          '''),
          "Eine Richtung schneidet ab, die andere geht zur nächsten ganzen Zahl nach oben.",
          ein=[["3.2"], ["7.9"], ["-1.2"]],
          falsch=[c('''
            const n = Number(input("Zahl: "))
            console.log("Unten:", n)
            console.log("Oben:", n)
          ''')]),
        A("Ein Wurf", "Wirf einmal einen Würfel von 1 bis 6 und gib ihn hinter dem Wort Wurf aus. Der Wurf soll aus dem Zufall kommen.",
          c('''
            const wurf = Math.floor(Math.random() * 6) + 1
            console.log("Wurf:", wurf)
          '''),
          "Sechs Möglichkeiten, dann eins dazu, damit die 0 nicht vorkommt. In JSLab ist der erste Wurf fest.",
          req=ZUFALL,
          falsch=[c('''
            console.log("Wurf:", 0)
          ''')]),
        A("Fünf Würfe", "Wirf fünfmal einen Würfel von 1 bis 6. Gib alle fünf Würfe in einer Zeile aus, hinter dem Wort Würfel, durch Leerzeichen getrennt.",
          c('''
            const wuerfe = []
            for (let i = 0; i < 5; i = i + 1) {
                wuerfe.push(Math.floor(Math.random() * 6) + 1)
            }
            console.log("Würfel:", wuerfe.join(" "))
          '''),
          "Fünf Aufrufe hintereinander. Die Folge ist in JSLab immer dieselbe.",
          req=ZUFALL,
          alt=[c('''
            let text = ""
            for (let i = 0; i < 5; i = i + 1) {
                const wurf = Math.floor(Math.random() * 6) + 1
                text = text + (i === 0 ? "" : " ") + wurf
            }
            console.log("Würfel:", text)
          ''')],
          falsch=[c('''
            console.log("Würfel:", 0)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Math.abs", "Liefert den Abstand zur Null, also den positiven Wert.", "Math.abs(-7)"),
    begriff("Math.max", "Liefert die größere der angegebenen Zahlen.", "Math.max(3, 9)"),
    begriff("Math.random", "Liefert eine Zahl von 0 bis knapp unter 1. In JSLab immer in derselben Folge.", "Math.random()"),
]

LESSONS.append(lektion(
    "l19", "map und filter", 3,
    "Aus einer Liste wird eine neue, ohne die alte zu ändern.",
    """
## map
```
const zahlen = [1, 2, 3]
const doppelt = zahlen.map(n => n * 2)
```
`map` ruft den Pfeil für jeden Eintrag auf und sammelt die Ergebnisse.

## filter
```
const grosse = zahlen.filter(n => n > 1)
```
`filter` behält nur die Einträge, bei denen der Pfeil `true` liefert.

Die ursprüngliche Liste bleibt. Du arbeitest mit der neuen.
""",
    'const zahlen = [1, 2, 3]\nconsole.log(zahlen.map(n => n * 2).join(" "))\nconsole.log(zahlen.filter(n => n > 1).join(" "))\n',
    "map verwandelt jeden Eintrag. filter behält nur manche. Die alte Liste bleibt.",
    [
        Q("Was macht map?", ["löscht die Liste", "baut eine neue Liste, Eintrag für Eintrag", "sortiert absteigend", "wirft einen Fehler"], 1,
          "Jeder alte Eintrag wird zu einem neuen."),
        Q("Was macht filter?", ["behält nur Einträge, die die Prüfung bestehen", "verdoppelt alles", "dreht die Liste um", "verbindet zu einem Text"], 1,
          "true bleibt, false fällt weg."),
        Q("Ändert map die ursprüngliche Liste?", ["ja", "nein", "nur bei Texten", "nur das erste Element"], 1,
          "Es entsteht eine neue Liste."),
    ],
    [
        A("Verdoppeln", "Im Programm stehen 1, 2, 3 und 4. Gib das Doppelte jeder Zahl in einer Zeile aus, durch Leerzeichen getrennt.",
          c('''
            const zahlen = [1, 2, 3, 4]
            console.log(zahlen.map(n => n * 2).join(" "))
          '''),
          "Aus jedem Eintrag wird ein neuer. Danach eine Zeile daraus machen.",
          req=[COMPREHENSION],
          alt=[c('''
            const zahlen = [1, 2, 3, 4]
            console.log(zahlen.map(function (n) { return n * 2 }).join(" "))
          ''')],
          falsch=[c('''
            console.log("1 2 3 4")
          ''')]),
        A("Quadrate", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Gib die Quadrate in einer Zeile aus, durch Leerzeichen getrennt.",
          c('''
            const zahlen = input("Zahlen: ").split(" ").map(t => Number(t))
            console.log(zahlen.map(n => n * n).join(" "))
          '''),
          "Erst Zahlen draus machen, dann jedes mit sich selbst malnehmen.",
          ein=[["2 5"], ["0"], ["3 1 4"]],
          req=[COMPREHENSION],
          falsch=[c('''
            const zeile = input("Zahlen: ")
            console.log(zeile)
          ''')]),
        A("Nur Positive", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Gib nur die Zahlen größer als 0 aus, in einer Zeile, durch Leerzeichen getrennt. Gibt es keine, gib keine aus.",
          c('''
            const zahlen = input("Zahlen: ").split(" ").map(t => Number(t))
            const gut = zahlen.filter(n => n > 0)
            if (gut.length === 0) {
                console.log("keine")
            } else {
                console.log(gut.join(" "))
            }
          '''),
          "Behalte nur, was die Prüfung besteht.",
          ein=[["3 -1 4 0"], ["-2 -5"], ["7"]],
          req=[COMPREHENSION],
          falsch=[c('''
            const zeile = input("Zahlen: ")
            console.log(zeile)
          ''')]),
        A("Lange Wörter", "Das Programm liest eine Zeile mit Wörtern ein. Gib nur die Wörter aus, die mindestens 4 Zeichen haben, durch Leerzeichen getrennt. Gibt es keine, gib keine aus.",
          c('''
            const woerter = input("Wörter: ").split(" ")
            const lang = woerter.filter(w => w.length >= 4)
            if (lang.length === 0) {
                console.log("keine")
            } else {
                console.log(lang.join(" "))
            }
          '''),
          "Die Länge des Wortes entscheidet, ob es bleibt.",
          ein=[["ich lerne javascript heute"], ["a bb"], ["Haus"]],
          req=[COMPREHENSION],
          falsch=[c('''
            const zeile = input("Wörter: ")
            console.log(zeile)
          ''')]),
        A("Anfangsbuchstaben", "Das Programm liest eine Zeile mit Wörtern ein. Gib die Anfangsbuchstaben direkt hintereinander aus, in Großbuchstaben.",
          c('''
            const woerter = input("Wörter: ").split(" ")
            const buchstaben = woerter.map(w => w[0].toUpperCase())
            console.log(buchstaben.join(""))
          '''),
          "Von jedem Wort das erste Zeichen, dann groß, dann ohne Lücke verbinden.",
          ein=[["lena berg"], ["Max Otto Mustermann"]],
          req=[COMPREHENSION],
          falsch=[c('''
            const zeile = input("Wörter: ")
            console.log(zeile[0])
          ''')]),
        A("Bruttopreise", "Im Programm stehen die Nettopreise 10 und 20. Gib die Bruttopreise mit 19 Prozent Steuer aus, mit zwei Nachkommastellen, in einer Zeile, durch Leerzeichen getrennt.",
          c('''
            const netto = [10, 20]
            const brutto = netto.map(n => (n * 1.19).toFixed(2))
            console.log(brutto.join(" "))
          '''),
          "Jeder Preis wird mit 1.19 malgenommen und auf zwei Stellen gebracht.",
          req=[COMPREHENSION, OHNE("11.90")],
          falsch=[c('''
            console.log("10.00 20.00")
          ''')]),
        A("Gerade mal zehn", "Im Programm stehen 1, 2, 3, 4, 5 und 6. Behalte die geraden Zahlen und nimm jede davon mal zehn. Gib sie in einer Zeile aus, durch Leerzeichen getrennt.",
          c('''
            const zahlen = [1, 2, 3, 4, 5, 6]
            const neu = zahlen.filter(n => n % 2 === 0).map(n => n * 10)
            console.log(neu.join(" "))
          '''),
          "Zuerst auswählen, dann verwandeln. Die Reihenfolge der Schritte ist die Lesereihenfolge.",
          req=[COMPREHENSION, OHNE("20 40 60")],
          alt=[c('''
            const zahlen = [1, 2, 3, 4, 5, 6]
            console.log(zahlen.filter(n => n % 2 === 0).map(n => n * 10).join(" "))
          ''')],
          falsch=[c('''
            console.log("1 2 3 4 5 6")
          ''')]),
        A("Grüße", "Das Programm liest eine Zeile mit Namen ein. Gib für jeden Namen eine eigene Zeile aus: Hallo und der Name.",
          c('''
            const namen = input("Namen: ").split(" ")
            const zeilen = namen.map(name => "Hallo " + name)
            for (const zeile of zeilen) {
                console.log(zeile)
            }
          '''),
          "Aus jedem Namen wird ein ganzer Satz. Danach Zeile für Zeile ausgeben.",
          ein=[["Lena Tom"], ["Ida"]],
          req=[COMPREHENSION],
          alt=[c('''
            const namen = input("Namen: ").split(" ")
            namen.map(name => console.log("Hallo", name))
          ''')],
          falsch=[c('''
            const zeile = input("Namen: ")
            console.log("Hallo")
          ''')]),
    ]))

GLOSSARY += [
    begriff("map", "Baut eine neue Liste, indem jeder Eintrag verwandelt wird.", "zahlen.map(n => n * 2)"),
    begriff("filter", "Baut eine neue Liste und behält nur Einträge, die die Prüfung bestehen.", "zahlen.filter(n => n > 0)"),
]

LESSONS.append(lektion(
    "l20", "JSON", 3,
    "JSON ist Text, in dem Objekte und Listen stehen. So wandern Daten durch Dateien und Netze.",
    """
## Text und Objekt
```
const text = JSON.stringify({ name: "Lena", alter: 31 })
const person = JSON.parse(text)
console.log(person.name)
```
`JSON.stringify` macht aus einem Wert eine Zeile. `JSON.parse` macht aus einer gültigen Zeile wieder einen Wert. Texte und Namen stehen dabei in doppelten Anführungszeichen.

Kaputter Text wirft einen Fehler. In dieser Lektion sind die Zeilen gültig.
""",
    'const text = JSON.stringify({ name: "Lena", alter: 31 })\nconsole.log(text)\nconst person = JSON.parse(text)\nconsole.log(person.name)\n',
    "stringify speichert, parse liest. Feldnamen stehen im Text in Anführungszeichen.",
    [
        Q("Was liefert JSON.stringify?", ["ein Objekt", "Text", "eine Zahl", "immer einen Fehler"], 1,
          "Es wird eine Zeichenkette."),
        Q("Was macht JSON.parse?", ["löscht den Text", "baut aus gültigem Text wieder einen Wert", "gibt nur die Länge aus", "schreibt eine Datei"], 1,
          "Aus der Zeile wird wieder ein Objekt oder eine Liste."),
        Q("Welche Anführungszeichen verlangt der Text?", ["einfache", "doppelte", "Backticks", "keine"], 1,
          "JSON schreibt Texte mit doppelten Anführungszeichen."),
    ],
    [
        A("Person als Zeile", "Leg eine Person Lena mit Alter 31 ab und gib sie als eine Datenzeile aus.",
          c('''
            const person = { name: "Lena", alter: 31 }
            console.log(JSON.stringify(person))
          '''),
          "Aus dem Objekt wird eine einzige Zeile Text.",
          req=[DICT, R(r"JSON\.stringify", "Mach aus dem Objekt eine Datenzeile.")],
          alt=[c('''
            const person = {}
            person.name = "Lena"
            person.alter = 31
            console.log(JSON.stringify(person))
          ''')],
          falsch=[c('''
            console.log("Lena", 31)
          ''')]),
        A("Name aus der Zeile", "Das Programm liest eine Datenzeile mit einem Namen ein und gibt nur den Namen aus.",
          c('''
            const person = JSON.parse(input("Daten: "))
            console.log(person.name)
          '''),
          "Aus der Zeile wird ein Objekt. Danach das Feld.",
          ein=[['{"name":"Lena"}'], ['{"name":"Tom","alter":12}']],
          req=[R(r"JSON\.parse", "Lies die Datenzeile ein.")],
          falsch=[c('''
            console.log(input("Daten: "))
          ''')]),
        A("Zwei Felder", "Das Programm liest eine Datenzeile mit name und stadt ein. Gib eine Zeile aus: der Name wohnt in der Stadt.",
          c('''
            const person = JSON.parse(input("Daten: "))
            console.log(person.name, "wohnt in", person.stadt)
          '''),
          "Beide Felder kommen aus dem gelesenen Objekt.",
          ein=[['{"name":"Lena","stadt":"Köln"}'], ['{"name":"Tom","stadt":"Rom"}']],
          req=[R(r"JSON\.parse", "Lies die Datenzeile ein.")],
          alt=[c('''
            const person = JSON.parse(input("Daten: "))
            console.log(person.name + " wohnt in " + person.stadt)
          ''')],
          falsch=[c('''
            console.log("wohnt in")
          ''')]),
        A("Summe aus der Liste", "Das Programm liest eine Datenzeile ein, die eine Liste von Zahlen ist. Gib die Summe hinter dem Wort Summe aus.",
          c('''
            const zahlen = JSON.parse(input("Daten: "))
            let summe = 0
            for (const z of zahlen) {
                summe = summe + z
            }
            console.log("Summe:", summe)
          '''),
          "Die Zeile wird eine Liste. Danach ganz normal addieren.",
          ein=[["[4,7,1]"], ["[10]"], ["[2,2,2,2]"]],
          req=[R(r"JSON\.parse", "Lies die Datenzeile ein.")],
          falsch=[c('''
            const text = input("Daten: ")
            console.log("Summe:", text.length)
          ''')]),
        A("Aus den Eingaben", "Das Programm liest einen Namen und ein Alter ein. Gib eine Datenzeile mit den Feldern name und alter aus. Das Alter soll eine Zahl sein, kein Text.",
          c('''
            const person = { name: input("Name: "), alter: Number(input("Alter: ")) }
            console.log(JSON.stringify(person))
          '''),
          "Erst das Objekt bauen, dann zur Zeile machen. Das Alter vorher zur Zahl machen.",
          ein=[["Lena", "31"], ["Tom", "12"]],
          req=[R(r"JSON\.stringify", "Mach aus dem Objekt eine Datenzeile.")],
          falsch=[c('''
            const name = input("Name: ")
            const alter = input("Alter: ")
            console.log(name, alter)
          ''')]),
        A("Namen aus der Liste", "Das Programm liest eine Datenzeile ein: eine Liste von Personen mit Feld name. Gib jeden Namen in einer eigenen Zeile aus.",
          c('''
            const leute = JSON.parse(input("Daten: "))
            for (const person of leute) {
                console.log(person.name)
            }
          '''),
          "Die Zeile wird eine Liste. Von jedem Eintrag das Namensfeld.",
          ein=[['[{"name":"Lena"},{"name":"Tom"}]'], ['[{"name":"Ida"}]']],
          req=[R(r"JSON\.parse", "Lies die Datenzeile ein.")],
          falsch=[c('''
            console.log(input("Daten: "))
          ''')]),
        A("Stadt ergänzen", "Eine Person heißt Lena und ist 31. Ergänze die Stadt Köln und gib danach die ganze Person als Datenzeile aus.",
          c('''
            const person = { name: "Lena", alter: 31 }
            person.stadt = "Köln"
            console.log(JSON.stringify(person))
          '''),
          "Ein neues Feld anhängen, dann die Zeile erzeugen.",
          req=[R(r"JSON\.stringify", "Mach aus dem Objekt eine Datenzeile.")],
          falsch=[c('''
            console.log("Lena")
          ''')]),
        A("Anzahl der Felder", "Das Programm liest eine Datenzeile eines Objekts ein und gibt aus, wie viele Felder es hat, hinter dem Wort Felder.",
          c('''
            const obj = JSON.parse(input("Daten: "))
            console.log("Felder:", Object.keys(obj).length)
          '''),
          "Die Namen der Felder lassen sich als Liste holen. Deren Länge ist die Anzahl.",
          ein=[['{"name":"Lena"}'], ['{"a":1,"b":2,"c":3}']],
          req=[R(r"JSON\.parse", "Lies die Datenzeile ein.")],
          falsch=[c('''
            const text = input("Daten: ")
            console.log("Felder:", text.length)
          ''')]),
    ]))

GLOSSARY += [
    begriff("JSON.stringify", "Macht aus einem Wert eine JSON-Zeile.", 'JSON.stringify({ name: "Lena" })'),
    begriff("JSON.parse", "Macht aus einer JSON-Zeile wieder einen Wert.", 'JSON.parse(text)'),
]

LESSONS.append(lektion(
    "l21", "Dateien", 3,
    "Programme können Text ablegen und später wieder lesen. In JSLab geht das nur im Arbeitsordner.",
    """
## Lesen und schreiben
```
const fs = require("fs")
fs.writeFileSync("gruss.txt", "Hallo\\n")
const text = fs.readFileSync("gruss.txt", "utf8")
console.log(text)
```
`require("fs")` holt die Dateihilfe. `writeFileSync` schreibt die Datei neu. `readFileSync` liest sie als Text. Pfade dürfen den Arbeitsordner nicht verlassen.

Eine neue Datei entsteht beim Schreiben. Steht sie schon da, wird sie ersetzt.
""",
    'const fs = require("fs")\nfs.writeFileSync("gruss.txt", "Hallo")\nconsole.log(fs.readFileSync("gruss.txt", "utf8"))\n',
    "Erst require, dann schreiben oder lesen. Der Name der Datei ist ein Text.",
    [
        Q("Womit holst du die Dateihilfe?", ["Math.datei", 'require("fs")', "input", "JSON.parse"], 1,
          "fs ist das Modul für Dateien."),
        Q("Was macht writeFileSync mit einer vorhandenen Datei?", ["hängt immer an", "ersetzt den Inhalt", "löscht nur die erste Zeile", "liest sie"], 1,
          "Der neue Text ist danach der ganze Inhalt."),
        Q("Wo dürfen Dateien in JSLab liegen?", ["überall auf dem Rechner", "nur im Arbeitsordner", "nur im Internet", "nirgends"], 1,
          "Ein Pfad nach oben ist verboten."),
    ],
    [
        A("Gruß speichern", "Schreib das Wort Hallo in die Datei gruss.txt und gib danach genau den Inhalt dieser Datei aus.",
          c('''
            const fs = require("fs")
            fs.writeFileSync("gruss.txt", "Hallo")
            console.log(fs.readFileSync("gruss.txt", "utf8"))
          '''),
          "Schreiben und direkt wieder lesen. Ausgegeben wird, was in der Datei steht.",
          req=[IMPORT, DATEI],
          alt=[c('''
            const dateien = require("fs")
            dateien.writeFileSync("gruss.txt", "Hallo")
            console.log(dateien.readFileSync("gruss.txt", "utf8"))
          ''')],
          falsch=[c('''
            console.log("Tschüss")
          ''')]),
        A("Drei Zeilen zählen", "Schreib die Zeilen Anna, Ben und Clara in die Datei namen.txt, jede in einer eigenen Zeile. Lies die Datei und gib die Anzahl der Zeilen hinter dem Wort Zeilen aus.",
          c('''
            const fs = require("fs")
            fs.writeFileSync("namen.txt", "Anna\\nBen\\nClara\\n")
            const zeilen = fs.readFileSync("namen.txt", "utf8").trim().split("\\n")
            console.log("Zeilen:", zeilen.length)
          '''),
          "Beim Schreiben trennt ein Zeilenumbruch. Beim Lesen zerlegst du daran.",
          req=[IMPORT, DATEI, OHNE("3")],
          falsch=[c('''
            console.log("Zeilen:", 0)
          ''')]),
        A("Eingabe sichern", "Das Programm liest eine Zeile ein, schreibt sie in die Datei notiz.txt und gibt danach den Dateiinhalt in Großbuchstaben aus.",
          c('''
            const fs = require("fs")
            const text = input("Notiz: ")
            fs.writeFileSync("notiz.txt", text)
            console.log(fs.readFileSync("notiz.txt", "utf8").toUpperCase())
          '''),
          "Erst speichern, dann lesen, dann groß.",
          ein=[["hallo"], ["Köln"]],
          req=[IMPORT, DATEI],
          falsch=[c('''
            input("Notiz: ")
            console.log("leer")
          ''')]),
        A("Summe aus der Datei", "Schreib die Zahlen 1 bis 5 in die Datei zahlen.txt, jede in einer eigenen Zeile. Lies sie und gib die Summe hinter dem Wort Summe aus.",
          c('''
            const fs = require("fs")
            fs.writeFileSync("zahlen.txt", "1\\n2\\n3\\n4\\n5\\n")
            const teile = fs.readFileSync("zahlen.txt", "utf8").trim().split("\\n")
            let summe = 0
            for (const teil of teile) {
                summe = summe + Number(teil)
            }
            console.log("Summe:", summe)
          '''),
          "Die Datei liefert Textzeilen. Jede Zeile wird eine Zahl, dann wird addiert.",
          req=[IMPORT, DATEI, OHNE("15")],
          falsch=[c('''
            console.log("Summe:", 0)
          ''')]),
        A("Drei Eingaben nummerieren", "Das Programm liest drei Zeilen ein, speichert sie in liste.txt und gibt sie danach nummeriert aus, beginnend bei 1. Vor jeder Zeile steht Nr, dann die Nummer, dann der Text.",
          c('''
            const fs = require("fs")
            const zeilen = [input("1: "), input("2: "), input("3: ")]
            fs.writeFileSync("liste.txt", zeilen.join("\\n"))
            const zurueck = fs.readFileSync("liste.txt", "utf8").split("\\n")
            for (let i = 0; i < zurueck.length; i = i + 1) {
                console.log("Nr " + (i + 1) + " " + zurueck[i])
            }
          '''),
          "Speichere alle drei, lies sie wieder, und setze die Nummer davor.",
          ein=[["Milch", "Brot", "Käse"], ["A", "B", "C"]],
          req=[IMPORT, DATEI],
          falsch=[c('''
            console.log(input("1: "))
            console.log(input("2: "))
            console.log(input("3: "))
          ''')]),
        A("Kopie", "Schreib Hallo JSLab in die Datei original.txt. Lies sie und schreib denselben Text in kopie.txt. Gib danach den Inhalt der Kopie aus.",
          c('''
            const fs = require("fs")
            fs.writeFileSync("original.txt", "Hallo JSLab")
            const text = fs.readFileSync("original.txt", "utf8")
            fs.writeFileSync("kopie.txt", text)
            console.log(fs.readFileSync("kopie.txt", "utf8"))
          '''),
          "Zwei Dateien. Der Text geht über den gelesenen Inhalt in die zweite.",
          req=[IMPORT, DATEI],
          falsch=[c('''
            console.log("Hallo")
          ''')]),
        A("Wörter in der Datei", "Schreib den Satz die katze schläft in die Datei satz.txt. Lies ihn und gib die Anzahl der Wörter hinter dem Wort Wörter aus. Wörter sind durch ein Leerzeichen getrennt.",
          c('''
            const fs = require("fs")
            fs.writeFileSync("satz.txt", "die katze schläft")
            const text = fs.readFileSync("satz.txt", "utf8")
            console.log("Wörter:", text.split(" ").length)
          '''),
          "Nach dem Lesen wie gewohnt am Leerzeichen zerlegen.",
          req=[IMPORT, DATEI, OHNE("3")],
          falsch=[c('''
            console.log("Wörter:", 1)
          ''')]),
        A("Ersetzen", "Schreib Hund und Katze in die Datei text.txt, getrennt durch ein Leerzeichen. Lies die Datei, ersetze Hund durch Maus und schreib das Ergebnis zurück. Gib danach den neuen Inhalt aus.",
          c('''
            const fs = require("fs")
            fs.writeFileSync("text.txt", "Hund und Katze")
            const text = fs.readFileSync("text.txt", "utf8")
            const neu = text.replace("Hund", "Maus")
            fs.writeFileSync("text.txt", neu)
            console.log(fs.readFileSync("text.txt", "utf8"))
          '''),
          "Lesen, einen neuen Text bauen, denselben Dateinamen noch einmal schreiben.",
          req=[IMPORT, DATEI],
          alt=[c('''
            const fs = require("fs")
            fs.writeFileSync("text.txt", "Hund und Katze")
            const teile = fs.readFileSync("text.txt", "utf8").split(" ")
            teile[0] = "Maus"
            fs.writeFileSync("text.txt", teile.join(" "))
            console.log(fs.readFileSync("text.txt", "utf8"))
          ''')],
          falsch=[c('''
            console.log("Hund und Katze")
          ''')]),
    ]))

GLOSSARY += [
    begriff("require", "Holt ein Modul. Für Dateien ist es fs.", 'require("fs")'),
    begriff("writeFileSync", "Schreibt Text in eine Datei und ersetzt, was vorher da war.", 'fs.writeFileSync("a.txt", "Hallo")'),
    begriff("readFileSync", "Liest eine Datei als Text.", 'fs.readFileSync("a.txt", "utf8")'),
]
