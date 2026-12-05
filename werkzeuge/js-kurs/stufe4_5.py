# Stufe 4 und 5 – Klassen (l22–l24) und Projekte (l25–l27), JavaScript
from baukasten import A, Q, R, OHNE, WHILE, FOR, LISTE, DEF, RUECKGABE, KLASSE, VERERBUNG, IMPORT, DATEI, c, lektion, begriff

LESSONS = []
GLOSSARY = []

ZUFALL = [R(r"Math\.random", "Die Zahl soll vom Zufall kommen, nicht als feste Zahl im Code stehen.")]

LESSONS.append(lektion(
    "l22", "Eigene Klassen", 4,
    "Dinge mit denselben Feldern bekommen eine eigene Bauanleitung.",
    """
## class
```
class Hund {
    constructor(name, alter) {
        this.name = name
        this.alter = alter
    }
}
const bello = new Hund("Bello", 3)
console.log(bello.name)
```
`constructor` läuft bei `new`. `this` ist das neue Ding. Danach erreichst du die Felder wie bei einem Objekt.

Jedes `new` erzeugt ein eigenes Ding. Bello und Luna teilen sich den Namen nicht.
""",
    'class Hund {\n    constructor(name, alter) {\n        this.name = name\n        this.alter = alter\n    }\n}\nconst bello = new Hund("Bello", 3)\nconsole.log(bello.name, "ist", bello.alter)\n',
    "class beschreibt die Sorte. new legt ein Ding an. this merkt sich die Felder.",
    [
        Q("Wann läuft der constructor?", ["beim Lesen der Datei", "bei jedem new", "nur beim ersten new", "nie"], 1,
          "Jedes neue Ding wird im constructor gefüllt."),
        Q("Was ist this im constructor?", ["die Klasse als Text", "das gerade erzeugte Ding", "immer das erste Ding", "die Konsole"], 1,
          "this.name speichert am neuen Ding."),
        Q("Teilen sich zwei new-Aufrufe ihre Felder?", ["ja", "nein, jedes Ding hat eigene Felder", "nur Zahlen", "nur wenn der Name gleich ist"], 1,
          "Jedes Ding ist ein eigenes Objekt."),
    ],
    [
        A("Zwei Hunde", "Beschreibe eine Sorte Hund mit Name und Alter. Lege Bello mit 3 Jahren und Luna mit 5 Jahren an. Gib für jeden eine Zeile aus: der Name, das Wort ist, das Alter, die Wörter Jahre alt.",
          c('''
            class Hund {
                constructor(name, alter) {
                    this.name = name
                    this.alter = alter
                }
            }
            const bello = new Hund("Bello", 3)
            const luna = new Hund("Luna", 5)
            console.log(bello.name, "ist", bello.alter, "Jahre alt.")
            console.log(luna.name, "ist", luna.alter, "Jahre alt.")
          '''),
          "Zwei Dinge aus derselben Bauanleitung. Jedes bekommt eigene Felder.",
          req=[KLASSE],
          alt=[c('''
            class Tier {
                constructor(name, alter) {
                    this.name = name
                    this.alter = alter
                }
            }
            const bello = new Tier("Bello", 3)
            const luna = new Tier("Luna", 5)
            console.log(bello.name + " ist " + bello.alter + " Jahre alt.")
            console.log(luna.name + " ist " + luna.alter + " Jahre alt.")
          ''')],
          falsch=[c('''
            console.log("Bello ist 0 Jahre alt.")
            console.log("Luna ist 0 Jahre alt.")
          ''')]),
        A("Punkt", "Beschreibe eine Sorte Punkt mit x und y. Das Programm liest beide Zahlen ein. Gib eine Zeile aus: Punkt, dann x, dann y.",
          c('''
            class Punkt {
                constructor(x, y) {
                    this.x = x
                    this.y = y
                }
            }
            const p = new Punkt(Number(input("x: ")), Number(input("y: ")))
            console.log("Punkt:", p.x, p.y)
          '''),
          "Die beiden Eingaben werden Zahlen und landen in den Feldern.",
          ein=[["2", "3"], ["0", "0"], ["-1", "4"]],
          req=[KLASSE],
          falsch=[c('''
            const x = Number(input("x: "))
            const y = Number(input("y: "))
            console.log("Punkt:", x + y)
          ''')]),
        A("Rechteckfelder", "Beschreibe eine Sorte Rechteck mit Breite und Höhe. Lege eines mit Breite 4 und Höhe 7 an. Gib Breite und Höhe in zwei Zeilen aus, jeweils mit dem Wort davor.",
          c('''
            class Rechteck {
                constructor(breite, hoehe) {
                    this.breite = breite
                    this.hoehe = hoehe
                }
            }
            const r = new Rechteck(4, 7)
            console.log("Breite:", r.breite)
            console.log("Höhe:", r.hoehe)
          '''),
          "Die beiden Maße sind Felder des Dings.",
          req=[KLASSE],
          falsch=[c('''
            console.log("Breite:", 7)
            console.log("Höhe:", 4)
          ''')]),
        A("Startguthaben", "Beschreibe eine Sorte Konto mit einem Stand. Der Startstand kommt von außen. Lege ein Konto mit 50 an und gib den Stand hinter dem Wort Stand aus.",
          c('''
            class Konto {
                constructor(stand) {
                    this.stand = stand
                }
            }
            const k = new Konto(50)
            console.log("Stand:", k.stand)
          '''),
          "Der Startwert wird im constructor ins Feld gelegt.",
          req=[KLASSE],
          falsch=[c('''
            console.log("Stand:", 0)
          ''')]),
        A("Bücher", "Beschreibe eine Sorte Buch mit Titel. Lege drei Bücher an: Emma, Faust, Krabat. Gib jeden Titel in einer eigenen Zeile aus.",
          c('''
            class Buch {
                constructor(titel) {
                    this.titel = titel
                }
            }
            const buecher = [new Buch("Emma"), new Buch("Faust"), new Buch("Krabat")]
            for (const buch of buecher) {
                console.log(buch.titel)
            }
          '''),
          "Die drei Dinge stehen in einer Liste. Von jedem nur der Titel.",
          req=[KLASSE, FOR],
          alt=[c('''
            class Buch {
                constructor(titel) {
                    this.titel = titel
                }
            }
            console.log(new Buch("Emma").titel)
            console.log(new Buch("Faust").titel)
            console.log(new Buch("Krabat").titel)
          ''')],
          falsch=[c('''
            console.log("keine Buecher")
          ''')]),
        A("Nachtragen", "Beschreibe eine Sorte Spiel mit Name und Punkten. Mia startet mit 10. Gib den Stand aus. Setze danach 15 Punkte und gib den Stand noch einmal aus, jedes Mal in der Form Mia: und die Zahl.",
          c('''
            class Spiel {
                constructor(name, punkte) {
                    this.name = name
                    this.punkte = punkte
                }
            }
            const s = new Spiel("Mia", 10)
            console.log(s.name + ":", s.punkte)
            s.punkte = 15
            console.log(s.name + ":", s.punkte)
          '''),
          "Felder darf man nach dem Anlegen noch ändern.",
          req=[KLASSE],
          falsch=[c('''
            console.log("Mia:", 10)
            console.log("Mia:", 10)
          ''')]),
        A("Wie viele Erwachsene", "Beschreibe eine Sorte Person mit Name und Alter. Lege Lena 31, Tom 12, Ida 18 und Kai 7 an. Gib aus, wie viele mindestens 18 sind, hinter dem Wort Anzahl.",
          c('''
            class Person {
                constructor(name, alter) {
                    this.name = name
                    this.alter = alter
                }
            }
            const leute = [
                new Person("Lena", 31),
                new Person("Tom", 12),
                new Person("Ida", 18),
                new Person("Kai", 7),
            ]
            let anzahl = 0
            for (const person of leute) {
                if (person.alter >= 18) {
                    anzahl = anzahl + 1
                }
            }
            console.log("Anzahl:", anzahl)
          '''),
          "Vier Dinge, dann zählen, wer die Grenze erreicht.",
          req=[KLASSE, OHNE("2")],
          falsch=[c('''
            console.log("Anzahl:", 4)
          ''')]),
        A("Aus der Eingabe", "Beschreibe eine Sorte Person mit Name und Stadt. Das Programm liest beides ein. Gib eine Zeile aus: der Name wohnt in der Stadt.",
          c('''
            class Person {
                constructor(name, stadt) {
                    this.name = name
                    this.stadt = stadt
                }
            }
            const p = new Person(input("Name: "), input("Stadt: "))
            console.log(p.name, "wohnt in", p.stadt)
          '''),
          "Beide Eingaben werden Felder. Der Satz entsteht danach.",
          ein=[["Lena", "Köln"], ["Tom", "Rom"]],
          req=[KLASSE],
          falsch=[c('''
            const name = input("Name: ")
            const stadt = input("Stadt: ")
            console.log(stadt, "wohnt in", name)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Klasse", "Bauanleitung für Dinge mit denselben Feldern.", "class Hund { }"),
    begriff("constructor", "Läuft bei new und füllt das neue Ding.", "constructor(name) { this.name = name }"),
    begriff("this", "Das Ding, das gerade erzeugt oder benutzt wird.", "this.name"),
    begriff("Instanz", "Ein konkretes Ding, das mit new aus einer Klasse entstanden ist.", 'new Hund("Bello", 3)'),
]

LESSONS.append(lektion(
    "l23", "Methoden", 4,
    "Ein Ding kann nicht nur Felder haben, sondern auch etwas tun.",
    """
## Methoden
```
class Rechteck {
    constructor(b, h) {
        this.b = b
        this.h = h
    }
    flaeche() {
        return this.b * this.h
    }
}
console.log(new Rechteck(4, 7).flaeche())
```
Eine Methode ist eine Funktion im Ding. `this` meint das Ding, an dem du sie aufrufst. `return` liefert das Ergebnis an den Aufrufer.
""",
    'class Rechteck {\n    constructor(b, h) {\n        this.b = b\n        this.h = h\n    }\n    flaeche() {\n        return this.b * this.h\n    }\n}\nconsole.log(new Rechteck(4, 7).flaeche())\n',
    "Methoden stehen in der Klasse. Aufgerufen werden sie am Ding, mit einem Punkt.",
    [
        Q("Woran rufst du eine Methode auf?", ["am Klassennamen ohne Ding", "am konkreten Ding", "nur in der Konsole als Text", "nur einmal im Programm"], 1,
          "ding.methode() gehört zu diesem Ding."),
        Q("Was ist this in einer Methode?", ["immer das erste erzeugte Ding", "das Ding, an dem die Methode gerade läuft", "die Klasse", "undefined"], 1,
          "this.b ist das Feld genau dieses Dings."),
        Q("Wohin liefert return in einer Methode?", ["immer in eine Datei", "an den Aufrufer", "in den constructor", "in die Konsole, automatisch"], 1,
          "Der Aufrufer entscheidet, ob er ausgibt."),
    ],
    [
        A("Fläche und Umfang", "Ein Rechteck kennt Breite und Höhe. Es kann die Fläche und den Umfang liefern. Lege eines mit Breite 4 und Höhe 7 an. Gib die Fläche hinter dem Wort Fläche aus, darunter den Umfang hinter dem Wort Umfang.",
          c('''
            class Rechteck {
                constructor(b, h) {
                    this.b = b
                    this.h = h
                }
                flaeche() {
                    return this.b * this.h
                }
                umfang() {
                    return 2 * (this.b + this.h)
                }
            }
            const r = new Rechteck(4, 7)
            console.log("Fläche:", r.flaeche())
            console.log("Umfang:", r.umfang())
          '''),
          "Zwei Methoden, beide benutzen die Felder dieses Dings.",
          req=[KLASSE, RUECKGABE, OHNE("28"), OHNE("22")],
          alt=[c('''
            class Rechteck {
                constructor(b, h) {
                    this.b = b
                    this.h = h
                }
                flaeche() {
                    return this.h * this.b
                }
                umfang() {
                    return this.b + this.b + this.h + this.h
                }
            }
            const r = new Rechteck(4, 7)
            console.log("Fläche:", r.flaeche())
            console.log("Umfang:", r.umfang())
          ''')],
          falsch=[c('''
            console.log("Fläche:", 4)
            console.log("Umfang:", 7)
          ''')]),
        A("Bellen", "Ein Hund hat einen Namen und kann bellen. Das Ergebnis ist der Name, das Wort sagt und Wuff. Lege Bello und Luna an und gib beide Sätze aus.",
          c('''
            class Hund {
                constructor(name) {
                    this.name = name
                }
                bellen() {
                    return this.name + " sagt Wuff"
                }
            }
            console.log(new Hund("Bello").bellen())
            console.log(new Hund("Luna").bellen())
          '''),
          "Die Methode baut den Satz aus dem eigenen Namen.",
          req=[KLASSE, RUECKGABE],
          falsch=[c('''
            console.log("Wuff")
            console.log("Wuff")
          ''')]),
        A("Konto bewegen", "Ein Konto startet bei 0. Einzahlen erhöht den Stand, Abheben senkt ihn, aber nur wenn genug da ist. Sonst bleibt der Stand und es kommt Nicht genug. Baue 50 ein, hebe 20 ab, versuche 100 abzuheben und gib nach jedem Schritt den Stand hinter dem Wort Stand aus.",
          c('''
            class Konto {
                constructor() {
                    this.stand = 0
                }
                einzahlen(betrag) {
                    this.stand = this.stand + betrag
                }
                abheben(betrag) {
                    if (betrag > this.stand) {
                        console.log("Nicht genug.")
                    } else {
                        this.stand = this.stand - betrag
                    }
                }
            }
            const k = new Konto()
            k.einzahlen(50)
            console.log("Stand:", k.stand)
            k.abheben(20)
            console.log("Stand:", k.stand)
            k.abheben(100)
            console.log("Stand:", k.stand)
          '''),
          "Abheben prüft zuerst den Stand. Der abgelehnte Schritt ändert nichts.",
          req=[KLASSE],
          falsch=[c('''
            console.log("Stand:", 50)
            console.log("Stand:", 50)
            console.log("Stand:", 50)
          ''')]),
        A("Temperatur", "Eine Temperatur speichert Grad Celsius. Sie kann Fahrenheit und Kelvin liefern. Fahrenheit ist Celsius mal 9 durch 5 plus 32. Kelvin ist Celsius plus 273.15. Das Programm liest Celsius ein. Gib beide Werte mit einer Nachkommastelle aus, mit dem Wort davor.",
          c('''
            class Temperatur {
                constructor(c) {
                    this.c = c
                }
                fahrenheit() {
                    return this.c * 9 / 5 + 32
                }
                kelvin() {
                    return this.c + 273.15
                }
            }
            const t = new Temperatur(Number(input("Celsius: ")))
            console.log("Fahrenheit:", t.fahrenheit().toFixed(1))
            console.log("Kelvin:", t.kelvin().toFixed(1))
          '''),
          "Beide Umrechnungen sind Methoden. Gerundet wird bei der Ausgabe.",
          ein=[["0"], ["100"], ["20"]],
          req=[KLASSE, RUECKGABE],
          falsch=[c('''
            const c = Number(input("Celsius: "))
            console.log("Fahrenheit:", c)
            console.log("Kelvin:", c)
          ''')]),
        A("Voller Name", "Eine Person hat Vorname und Nachname und kann den vollen Namen liefern, mit einem Leerzeichen. Das Programm liest beide ein und gibt den vollen Namen aus.",
          c('''
            class Person {
                constructor(vor, nach) {
                    this.vor = vor
                    this.nach = nach
                }
                voll() {
                    return this.vor + " " + this.nach
                }
            }
            const p = new Person(input("Vorname: "), input("Nachname: "))
            console.log(p.voll())
          '''),
          "Die Methode setzt die beiden Felder zusammen.",
          ein=[["Lena", "Berg"], ["Max", "Mustermann"]],
          req=[KLASSE, RUECKGABE],
          falsch=[c('''
            console.log(input("Vorname: "))
            console.log(input("Nachname: "))
          ''')]),
        A("Zählerding", "Ein Zähler startet bei 0 und kann sich um 1 erhöhen. Der neue Stand wird zurückgegeben. Erhöhe zweimal und gib beide Stände aus.",
          c('''
            class Zaehler {
                constructor() {
                    this.n = 0
                }
                plus() {
                    this.n = this.n + 1
                    return this.n
                }
            }
            const z = new Zaehler()
            console.log(z.plus())
            console.log(z.plus())
          '''),
          "Der Stand liegt im Ding, nicht in der Methode allein.",
          req=[KLASSE, RUECKGABE],
          alt=[c('''
            class Zaehler {
                constructor() {
                    this.n = 0
                }
                plus() {
                    return this.n = this.n + 1
                }
            }
            const z = new Zaehler()
            console.log(z.plus())
            console.log(z.plus())
          ''')],
          falsch=[c('''
            console.log(0)
            console.log(0)
          ''')]),
        A("Kreis", "Ein Kreis kennt den Radius. Umfang ist 2 mal die Kreiszahl mal Radius, Fläche ist die Kreiszahl mal Radius mal Radius. Lege einen Kreis mit Radius 1 und einen mit Radius 2 an. Gib für jeden zuerst den Umfang und dann die Fläche aus, mit zwei Nachkommastellen und dem Wort davor. Schreib vor jeden Kreis eine Zeile Radius und die Zahl.",
          c('''
            class Kreis {
                constructor(r) {
                    this.r = r
                }
                umfang() {
                    return 2 * Math.PI * this.r
                }
                flaeche() {
                    return Math.PI * this.r * this.r
                }
            }
            for (const r of [1, 2]) {
                const k = new Kreis(r)
                console.log("Radius:", r)
                console.log("Umfang:", k.umfang().toFixed(2))
                console.log("Fläche:", k.flaeche().toFixed(2))
            }
          '''),
          "Die Kreiszahl liegt unter Math. Zwei Stellen erst bei der Ausgabe.",
          req=[KLASSE, RUECKGABE],
          falsch=[c('''
            console.log("Radius:", 0)
            console.log("Umfang:", "0.00")
            console.log("Fläche:", "0.00")
          ''')]),
        A("Beschreibung", "Ein Hund hat Name und Alter und kann einen Satz liefern: Hund, der Name, das Alter in Klammern, zum Beispiel Hund Bello (3). Gib den Satz für Bello mit 3 und für Luna mit 5 aus.",
          c('''
            class Hund {
                constructor(name, alter) {
                    this.name = name
                    this.alter = alter
                }
                text() {
                    return "Hund " + this.name + " (" + this.alter + ")"
                }
            }
            console.log(new Hund("Bello", 3).text())
            console.log(new Hund("Luna", 5).text())
          '''),
          "Der Satz wird in der Methode zusammengesetzt, nicht an der Aufrufstelle.",
          req=[KLASSE, RUECKGABE],
          alt=[c('''
            class Hund {
                constructor(name, alter) {
                    this.name = name
                    this.alter = alter
                }
                text() {
                    return `Hund ${this.name} (${this.alter})`
                }
            }
            console.log(new Hund("Bello", 3).text())
            console.log(new Hund("Luna", 5).text())
          ''')],
          falsch=[c('''
            console.log("Hund")
            console.log("Hund")
          ''')]),
    ]))

GLOSSARY += [
    begriff("Methode", "Eine Funktion, die zu einem Ding gehört und über den Punkt aufgerufen wird.", "r.flaeche()"),
]

LESSONS.append(lektion(
    "l24", "Vererbung", 4,
    "Spezielle Sorten übernehmen die Felder und Methoden einer gemeinsamen Sorte und ersetzen nur, was anders ist.",
    """
## extends und super
```
class Tier {
    constructor(name) {
        this.name = name
    }
    laut() {
        return "..."
    }
}
class Hund extends Tier {
    laut() {
        return "Wuff"
    }
}
```
`extends` heißt: Hund ist eine besondere Sorte Tier. Eine Methode mit demselben Namen ersetzt die geerbte.

Braucht die spezielle Sorte einen eigenen constructor, ruft sie zuerst `super(...)` auf und übergibt, was die gemeinsame Sorte braucht.
""",
    'class Tier {\n    constructor(name) {\n        this.name = name\n    }\n    laut() {\n        return "..."\n    }\n}\nclass Hund extends Tier {\n    laut() {\n        return "Wuff"\n    }\n}\nconst h = new Hund("Bello")\nconsole.log(h.name, "sagt", h.laut())\n',
    "extends übernimmt. Eine Methode mit gleichem Namen ersetzt die geerbte. super ruft die gemeinsame Sorte auf.",
    [
        Q("Was bedeutet extends?", ["die Klasse wird gelöscht", "die spezielle Sorte übernimmt von der gemeinsamen", "zwei Klassen werden addiert", "extends liest eine Datei"], 1,
          "Die spezielle Sorte startet mit allem, was die gemeinsame kann."),
        Q("Wann ersetzt eine Methode die geerbte?", ["nie", "wenn sie denselben Namen hat", "nur im constructor", "nur bei Zahlen"], 1,
          "Gleicher Name, neue Methode."),
        Q("Wozu dient super im constructor?", ["es löscht this", "es ruft den constructor der gemeinsamen Sorte auf", "es beendet das Programm", "es gibt true zurück"], 1,
          "Zuerst die gemeinsame Sorte füllen, dann die eigenen Felder."),
    ],
    [
        A("Tierlaute", "Eine gemeinsame Sorte Tier hat einen Namen und liefert den Laut .... Hund ersetzt den Laut durch Wuff, Katze durch Miau. Lege Bello und Mia an. Gib für beide eine Zeile aus: der Name sagt den Laut.",
          c('''
            class Tier {
                constructor(name) {
                    this.name = name
                }
                laut() {
                    return "..."
                }
            }
            class Hund extends Tier {
                laut() {
                    return "Wuff"
                }
            }
            class Katze extends Tier {
                laut() {
                    return "Miau"
                }
            }
            const tiere = [new Hund("Bello"), new Katze("Mia")]
            for (const tier of tiere) {
                console.log(tier.name, "sagt", tier.laut())
            }
          '''),
          "Name und Bauart kommen von der gemeinsamen Sorte. Nur der Laut ist speziell.",
          req=[KLASSE, VERERBUNG],
          alt=[c('''
            class Tier {
                constructor(name) {
                    this.name = name
                }
                laut() {
                    return "..."
                }
            }
            class Hund extends Tier {
                laut() {
                    return "Wuff"
                }
            }
            class Katze extends Tier {
                laut() {
                    return "Miau"
                }
            }
            const bello = new Hund("Bello")
            const mia = new Katze("Mia")
            console.log(bello.name + " sagt " + bello.laut())
            console.log(mia.name + " sagt " + mia.laut())
          ''')],
          falsch=[c('''
            console.log("Bello sagt ...")
            console.log("Mia sagt ...")
          ''')]),
        A("Chefgehalt", "Eine Mitarbeiterin hat Name und Monatsgehalt. Das Jahresgehalt ist das Monatsgehalt mal 12. Ein Chef hat zusätzlich einen Jahresbonus. Sein Jahresgehalt ist das normale plus den Bonus. Sara hat 3000 im Monat, Paul hat 5000 im Monat und 10000 Bonus. Gib beide Jahresgehälter hinter dem Namen aus.",
          c('''
            class Mitarbeiter {
                constructor(name, gehalt) {
                    this.name = name
                    this.gehalt = gehalt
                }
                jahresgehalt() {
                    return this.gehalt * 12
                }
            }
            class Chef extends Mitarbeiter {
                constructor(name, gehalt, bonus) {
                    super(name, gehalt)
                    this.bonus = bonus
                }
                jahresgehalt() {
                    return super.jahresgehalt() + this.bonus
                }
            }
            const sara = new Mitarbeiter("Sara", 3000)
            const paul = new Chef("Paul", 5000, 10000)
            console.log(sara.name + ":", sara.jahresgehalt())
            console.log(paul.name + ":", paul.jahresgehalt())
          '''),
          "Der Chef ruft zuerst die gemeinsame Rechnung auf und legt den Bonus oben drauf.",
          req=[KLASSE, VERERBUNG, RUECKGABE],
          falsch=[c('''
            console.log("Sara:", 3000)
            console.log("Paul:", 5000)
          ''')]),
        A("Formen", "Eine Form kann eine Fläche liefern. Ein Kreis macht das aus dem Radius, ein Rechteck aus Breite und Höhe. Lege einen Kreis mit Radius 2 und ein Rechteck mit Breite 3 und Höhe 4 an. Gib die Flächen mit zwei Nachkommastellen aus, mit dem Wort Kreis oder Rechteck davor.",
          c('''
            class Form {
                flaeche() {
                    return 0
                }
            }
            class Kreis extends Form {
                constructor(r) {
                    super()
                    this.r = r
                }
                flaeche() {
                    return Math.PI * this.r * this.r
                }
            }
            class Rechteck extends Form {
                constructor(b, h) {
                    super()
                    this.b = b
                    this.h = h
                }
                flaeche() {
                    return this.b * this.h
                }
            }
            console.log("Kreis:", new Kreis(2).flaeche().toFixed(2))
            console.log("Rechteck:", new Rechteck(3, 4).flaeche().toFixed(2))
          '''),
          "Beide ersetzen die Fläche. Die gemeinsame Sorte gibt nur die gemeinsame Form vor.",
          req=[KLASSE, VERERBUNG, RUECKGABE],
          falsch=[c('''
            console.log("Kreis:", "0.00")
            console.log("Rechteck:", "0.00")
          ''')]),
        A("Quadrat", "Ein Rechteck hat Breite und Höhe, Fläche und Umfang. Ein Quadrat ist ein Rechteck, bei dem beide Seiten gleich sind. Es braucht nur die eine Seitenlänge. Lege ein Quadrat mit Seite 5 an. Gib Fläche und Umfang hinter den Wörtern aus.",
          c('''
            class Rechteck {
                constructor(b, h) {
                    this.b = b
                    this.h = h
                }
                flaeche() {
                    return this.b * this.h
                }
                umfang() {
                    return 2 * (this.b + this.h)
                }
            }
            class Quadrat extends Rechteck {
                constructor(seite) {
                    super(seite, seite)
                }
            }
            const q = new Quadrat(5)
            console.log("Fläche:", q.flaeche())
            console.log("Umfang:", q.umfang())
          '''),
          "Das Quadrat muss Fläche und Umfang nicht neu schreiben. Es übergibt dieselbe Zahl zweimal.",
          req=[KLASSE, VERERBUNG, RUECKGABE, OHNE("25"), OHNE("20")],
          alt=[c('''
            class Rechteck {
                constructor(b, h) {
                    this.b = b
                    this.h = h
                }
                flaeche() {
                    return this.h * this.b
                }
                umfang() {
                    return this.b * 2 + this.h * 2
                }
            }
            class Quadrat extends Rechteck {
                constructor(seite) {
                    super(seite, seite)
                }
            }
            const q = new Quadrat(5)
            console.log("Fläche:", q.flaeche())
            console.log("Umfang:", q.umfang())
          ''')],
          falsch=[c('''
            console.log("Fläche:", 5)
            console.log("Umfang:", 5)
          ''')]),
        A("Gruß ersetzen", "Eine Person liefert den Satz Hallo und den Namen. Ein Gast ersetzt das durch Willkommen und den Namen. Lege Lena als Person und Tom als Gast an. Gib beide Sätze aus.",
          c('''
            class Person {
                constructor(name) {
                    this.name = name
                }
                gruss() {
                    return "Hallo " + this.name
                }
            }
            class Gast extends Person {
                gruss() {
                    return "Willkommen " + this.name
                }
            }
            console.log(new Person("Lena").gruss())
            console.log(new Gast("Tom").gruss())
          '''),
          "Dieselbe Methode, anderer Satz. Der Name bleibt geerbt.",
          req=[KLASSE, VERERBUNG, RUECKGABE],
          falsch=[c('''
            console.log("Hallo Lena")
            console.log("Hallo Tom")
          ''')]),
        A("Gemischte Liste", "Hund sagt Wuff, Katze sagt Miau, beide haben einen Namen von der gemeinsamen Sorte. Lege Bello, Mia und Rex an, Rex ist auch ein Hund. Gib für jeden den Satz Name sagt Laut aus.",
          c('''
            class Tier {
                constructor(name) {
                    this.name = name
                }
                laut() {
                    return "..."
                }
            }
            class Hund extends Tier {
                laut() {
                    return "Wuff"
                }
            }
            class Katze extends Tier {
                laut() {
                    return "Miau"
                }
            }
            const tiere = [new Hund("Bello"), new Katze("Mia"), new Hund("Rex")]
            for (const tier of tiere) {
                console.log(tier.name, "sagt", tier.laut())
            }
          '''),
          "Die Liste enthält verschiedene Sorten. Aufgerufen wird dieselbe Methode.",
          req=[KLASSE, VERERBUNG, FOR],
          falsch=[c('''
            console.log("Bello sagt Miau")
            console.log("Mia sagt Wuff")
            console.log("Rex sagt Miau")
          ''')]),
        A("Bonusfeld", "Ein Mitarbeiter hat Name und Monatsgehalt. Ein Chef hat zusätzlich einen Bonus. Der constructor des Chefs übernimmt Name und Gehalt und speichert den Bonus extra. Paul hat Gehalt 5000 und Bonus 10000. Gib Name, Gehalt und Bonus in drei Zeilen aus, mit dem Wort davor.",
          c('''
            class Mitarbeiter {
                constructor(name, gehalt) {
                    this.name = name
                    this.gehalt = gehalt
                }
            }
            class Chef extends Mitarbeiter {
                constructor(name, gehalt, bonus) {
                    super(name, gehalt)
                    this.bonus = bonus
                }
            }
            const paul = new Chef("Paul", 5000, 10000)
            console.log("Name:", paul.name)
            console.log("Gehalt:", paul.gehalt)
            console.log("Bonus:", paul.bonus)
          '''),
          "Zuerst die gemeinsame Sorte füllen, dann das eigene Feld.",
          req=[KLASSE, VERERBUNG],
          falsch=[c('''
            console.log("Name:", "Paul")
            console.log("Gehalt:", 0)
            console.log("Bonus:", 0)
          ''')]),
        A("Laut oder still", "Tier liefert den Laut .... Hund ersetzt ihn durch Wuff. Das Programm liest einen Namen und danach hund oder sonst ein. Bei hund gib den Hundelaut aus, sonst den normalen Tierlaut. Davor steht der Name und sagt.",
          c('''
            class Tier {
                constructor(name) {
                    this.name = name
                }
                laut() {
                    return "..."
                }
            }
            class Hund extends Tier {
                laut() {
                    return "Wuff"
                }
            }
            const name = input("Name: ")
            const art = input("Art: ")
            const tier = art === "hund" ? new Hund(name) : new Tier(name)
            console.log(tier.name, "sagt", tier.laut())
          '''),
          "Beide Sorten können in derselben Variablen stehen. Die Methode entscheidet den Laut.",
          ein=[["Bello", "hund"], ["Mia", "katze"], ["Rex", "hund"]],
          req=[KLASSE, VERERBUNG],
          falsch=[c('''
            const name = input("Name: ")
            console.log(name, "sagt", "...")
          ''')]),
    ]))

GLOSSARY += [
    begriff("extends", "Die spezielle Klasse übernimmt Felder und Methoden der gemeinsamen.", "class Hund extends Tier { }"),
    begriff("super", "Ruft constructor oder Methode der gemeinsamen Klasse auf.", "super(name)"),
]

LESSONS.append(lektion(
    "l25", "Projekt: Notenrechner", 5,
    "Ein kleines Programm für Noten: einlesen, zusammenfassen, einordnen.",
    """
## Was der Rechner können soll
Noten sind ganze Zahlen. 1 ist die beste, 6 die schlechteste. Bestanden ist eine Note bis 4.

In den Aufgaben liest du zuerst die Anzahl und danach so viele Noten, oder Zeilen bis zum Wort `ende`.

Der Durchschnitt bekommt eine Nachkommastelle, außer eine Aufgabe sagt ausdrücklich, dass gerundet werden soll.
""",
    'const noten = [2, 3, 4]\nlet summe = 0\nfor (const n of noten) {\n    summe = summe + n\n}\nconsole.log("Schnitt:", (summe / noten.length).toFixed(1))\n',
    "Erst sammeln, dann aus den gesammelten Noten rechnen.",
    [
        Q("Welche Note ist hier die beste?", ["6", "1", "4", "0"], 1, "1 ist die beste, 6 die schlechteste."),
        Q("Welche Noten sind bestanden?", ["nur 1", "1 bis 4", "5 und 6", "nur 6"], 1, "Bis 4 ist bestanden, ab 5 nicht."),
        Q("Was bedeutet eine Nachkommastelle bei 3?", ["3", "3.0", "30", "0.3"], 1, "toFixed(1) schreibt die Stelle auch bei einer glatten Zahl."),
    ],
    [
        A("Durchschnitt", "Das Programm liest zuerst, wie viele Noten kommen, danach die Noten selbst. Gib den Durchschnitt mit einer Nachkommastelle hinter dem Wort Schnitt aus.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            let summe = 0
            for (let i = 0; i < anzahl; i = i + 1) {
                summe = summe + Number(input("Note: "))
            }
            console.log("Schnitt:", (summe / anzahl).toFixed(1))
          '''),
          "Erst die Anzahl, dann genau so viele Noten. Teile durch die Anzahl.",
          ein=[["3", "2", "3", "4"], ["1", "5"], ["2", "1", "2"]],
          req=[FOR],
          alt=[c('''
            const anzahl = Number(input("Anzahl: "))
            const noten = []
            for (let i = 0; i < anzahl; i = i + 1) {
                noten.push(Number(input("Note: ")))
            }
            let summe = 0
            for (const note of noten) {
                summe = summe + note
            }
            console.log("Schnitt:", (summe / noten.length).toFixed(1))
          ''')],
          falsch=[c('''
            const anzahl = Number(input("Anzahl: "))
            const note = Number(input("Note: "))
            console.log("Schnitt:", note.toFixed(1))
          ''')]),
        A("Beste und schlechteste", "Das Programm liest die Anzahl und danach die Noten. Gib die beste Note, die schlechteste Note und die Spanne dazwischen aus, jeweils mit dem Wort davor. Die Spanne ist schlechteste minus beste.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            let beste = 6
            let schlechteste = 1
            for (let i = 0; i < anzahl; i = i + 1) {
                const note = Number(input("Note: "))
                if (note < beste) {
                    beste = note
                }
                if (note > schlechteste) {
                    schlechteste = note
                }
            }
            console.log("Beste:", beste)
            console.log("Schlechteste:", schlechteste)
            console.log("Spanne:", schlechteste - beste)
          '''),
          "Die beste ist die kleinste Zahl, die schlechteste die größte.",
          ein=[["3", "2", "5", "1"], ["2", "3", "3"], ["4", "1", "2", "2", "4"]],
          req=[FOR],
          alt=[c('''
            const anzahl = Number(input("Anzahl: "))
            const noten = []
            for (let i = 0; i < anzahl; i = i + 1) {
                noten.push(Number(input("Note: ")))
            }
            let beste = noten[0]
            let schlechteste = noten[0]
            for (const note of noten) {
                if (note < beste) {
                    beste = note
                }
                if (note > schlechteste) {
                    schlechteste = note
                }
            }
            console.log("Beste:", beste)
            console.log("Schlechteste:", schlechteste)
            console.log("Spanne:", schlechteste - beste)
          ''')],
          falsch=[c('''
            const anzahl = Number(input("Anzahl: "))
            const note = Number(input("Note: "))
            console.log("Beste:", note)
            console.log("Schlechteste:", note)
            console.log("Spanne:", 0)
          ''')]),
        A("Bestanden zählen", "Das Programm liest die Anzahl und danach die Noten. Eine Note bis 4 ist bestanden, ab 5 nicht. Gib beide Anzahlen aus, hinter den Wörtern Bestanden und Durchgefallen.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            let bestanden = 0
            let durchgefallen = 0
            for (let i = 0; i < anzahl; i = i + 1) {
                const note = Number(input("Note: "))
                if (note <= 4) {
                    bestanden = bestanden + 1
                } else {
                    durchgefallen = durchgefallen + 1
                }
            }
            console.log("Bestanden:", bestanden)
            console.log("Durchgefallen:", durchgefallen)
          '''),
          "Zwei Zähler. Jede Note landet in genau einem.",
          ein=[["3", "1", "4", "5"], ["1", "6"], ["2", "2", "2"]],
          req=[FOR],
          falsch=[c('''
            const anzahl = Number(input("Anzahl: "))
            console.log("Bestanden:", anzahl)
            console.log("Durchgefallen:", 0)
          ''')]),
        A("Schnitt reicht", "Das Programm liest die Anzahl und danach die Noten. Gib den Schnitt mit einer Nachkommastelle hinter dem Wort Schnitt aus. Darunter schnitt ja, wenn der Schnitt höchstens 4 ist, sonst schnitt nein.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            let summe = 0
            for (let i = 0; i < anzahl; i = i + 1) {
                summe = summe + Number(input("Note: "))
            }
            const schnitt = summe / anzahl
            console.log("Schnitt:", schnitt.toFixed(1))
            if (schnitt <= 4) {
                console.log("schnitt ja")
            } else {
                console.log("schnitt nein")
            }
          '''),
          "Erst den Schnitt rechnen, dann die Grenze prüfen.",
          ein=[["3", "2", "3", "4"], ["2", "5", "6"], ["1", "1"]],
          req=[FOR],
          falsch=[c('''
            const anzahl = Number(input("Anzahl: "))
            console.log("Schnitt:", "1.0")
            console.log("schnitt ja")
          ''')]),
        A("Bis ende", "Das Programm liest Zeilen, bis die Zeile ende kommt. Jede andere Zeile hat einen Namen, ein Leerzeichen und eine Note. Gib am Ende den Schnitt der Noten mit einer Nachkommastelle hinter dem Wort Schnitt aus.",
          c('''
            let summe = 0
            let anzahl = 0
            let zeile = input("Name und Note: ")
            while (zeile !== "ende") {
                const teile = zeile.split(" ")
                summe = summe + Number(teile[1])
                anzahl = anzahl + 1
                zeile = input("Name und Note: ")
            }
            console.log("Schnitt:", (summe / anzahl).toFixed(1))
          '''),
          "Der Name steht vorn, die Note nach dem Leerzeichen. ende zählt nicht mit.",
          ein=[["Lena 1", "Tom 3", "ende"], ["Ida 5", "ende"], ["Kai 2", "Mia 2", "Ole 5", "ende"]],
          req=[WHILE],
          falsch=[c('''
            const zeile = input("Name und Note: ")
            console.log("Schnitt:", "1.0")
          ''')]),
        A("Gerundet", "Das Programm liest die Anzahl und danach die Noten. Gib den Schnitt auf eine ganze Zahl gerundet hinter dem Wort Gerundet aus. 0.5 wird nach oben gerundet.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            let summe = 0
            for (let i = 0; i < anzahl; i = i + 1) {
                summe = summe + Number(input("Note: "))
            }
            console.log("Gerundet:", Math.round(summe / anzahl))
          '''),
          "Math.round rundet 0.5 nach oben.",
          ein=[["2", "2", "3"], ["3", "1", "1", "2"], ["2", "4", "5"]],
          req=[FOR],
          falsch=[c('''
            const anzahl = Number(input("Anzahl: "))
            const note = Number(input("Note: "))
            console.log("Gerundet:", note)
          ''')]),
        A("Verteilung", "Das Programm liest die Anzahl und danach die Noten, jede von 1 bis 6. Gib sechs Zeilen aus, von 1 bis 6. In jeder Zeile steht die Note, ein Doppelpunkt, ein Leerzeichen und wie oft sie vorkam.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            const zaehler = [0, 0, 0, 0, 0, 0]
            for (let i = 0; i < anzahl; i = i + 1) {
                const note = Number(input("Note: "))
                zaehler[note - 1] = zaehler[note - 1] + 1
            }
            for (let note = 1; note <= 6; note = note + 1) {
                console.log(note + ": " + zaehler[note - 1])
            }
          '''),
          "Sechs Fächer. Note 1 liegt im Fach 0.",
          ein=[["3", "1", "1", "2"], ["1", "6"]],
          req=[FOR, LISTE],
          falsch=[c('''
            console.log("1: 0")
            console.log("2: 0")
            console.log("3: 0")
            console.log("4: 0")
            console.log("5: 0")
            console.log("6: 0")
          ''')]),
        A("Kurzbericht", "Das Programm liest die Anzahl und danach die Noten. Gib vier Zeilen aus: Anzahl, Schnitt mit einer Nachkommastelle, Beste, Bestanden. Bestanden zählt Noten bis 4.",
          c('''
            const anzahl = Number(input("Anzahl: "))
            let summe = 0
            let beste = 6
            let bestanden = 0
            for (let i = 0; i < anzahl; i = i + 1) {
                const note = Number(input("Note: "))
                summe = summe + note
                if (note < beste) {
                    beste = note
                }
                if (note <= 4) {
                    bestanden = bestanden + 1
                }
            }
            console.log("Anzahl:", anzahl)
            console.log("Schnitt:", (summe / anzahl).toFixed(1))
            console.log("Beste:", beste)
            console.log("Bestanden:", bestanden)
          '''),
          "In einem Durchlauf merkst du dir Summe, beste Note und die bestandenen.",
          ein=[["3", "2", "5", "1"], ["1", "3"], ["4", "6", "6", "2", "4"]],
          req=[FOR],
          falsch=[c('''
            const anzahl = Number(input("Anzahl: "))
            console.log("Anzahl:", 0)
            console.log("Schnitt:", "0.0")
            console.log("Beste:", 6)
            console.log("Bestanden:", 0)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Durchschnitt", "Summe geteilt durch die Anzahl.", "summe / anzahl"),
]

LESSONS.append(lektion(
    "l26", "Projekt: Zahlenraten", 5,
    "Der Computer denkt sich eine Zahl und du tippst, bis du sie triffst.",
    """
## Immer dieselbe Folge
`Math.random()` startet in JSLab bei jedem Programmlauf gleich. Es gibt keinen eigenen Startwert, den du setzen kannst. Dieselbe Anzahl Aufrufe ergibt immer dieselben Zahlen.

Eine Zahl von 1 bis 10:
```
Math.floor(Math.random() * 10) + 1
```
Eine Zahl von 1 bis 100 entsteht genauso mit 100 statt 10. Der erste Aufruf im Programm legt die gedachte Zahl fest. Weitere Aufrufe würden eine andere Zahl liefern, darum nur einmal ziehen.
""",
    'const geheim = Math.floor(Math.random() * 10) + 1\nconsole.log("Geheim:", geheim)\n',
    "Einmal ziehen, dann raten. In JSLab kommt beim ersten Zug immer dieselbe Zahl.",
    [
        Q("Warum ist die gedachte Zahl in den Beispielen immer gleich?", ["Zufall ist kaputt", "JSLab startet die Folge jedes Mal gleich", "es gibt keine Zahlen", "input würfelt"], 1,
          "Dieselbe Anzahl Aufrufe, dieselben Zahlen."),
        Q("Was liefert Math.floor(Math.random() * 10) + 1?", ["eine Kommazahl", "eine ganze Zahl von 1 bis 10", "immer 0", "immer 10"], 1,
          "Zehn Möglichkeiten, plus 1, damit die 0 wegfällt."),
        Q("Was passiert, wenn du vor dem Raten noch einmal Math.random aufrufst?", ["nichts", "die gedachte Zahl ist eine andere", "das Programm endet", "es wird 0"], 1,
          "Jeder Aufruf rückt in der festen Folge weiter."),
    ],
    [
        A("Zahl zeigen", "Denk dir eine ganze Zahl von 1 bis 100 aus und gib sie hinter dem Wort Geheim aus.",
          c('''
            const geheim = Math.floor(Math.random() * 100) + 1
            console.log("Geheim:", geheim)
          '''),
          "Hundert Möglichkeiten, dann eins dazu. Nur ein Zug.",
          req=ZUFALL,
          alt=[c('''
            let geheim = Math.random()
            geheim = Math.floor(geheim * 100) + 1
            console.log("Geheim:", geheim)
          ''')],
          falsch=[c('''
            console.log("Geheim:", 0)
          ''')]),
        A("Ein Tipp", "Denk dir eine ganze Zahl von 1 bis 10 aus. Das Programm liest einen Tipp ein. Ist er kleiner, gib zu klein aus. Ist er größer, gib zu groß aus. Trifft er, gib treffer aus.",
          c('''
            const geheim = Math.floor(Math.random() * 10) + 1
            const tipp = Number(input("Tipp: "))
            if (tipp < geheim) {
                console.log("zu klein")
            } else if (tipp > geheim) {
                console.log("zu groß")
            } else {
                console.log("treffer")
            }
          '''),
          "Zieh die Zahl einmal, dann mit dem Tipp vergleichen.",
          ein=[["3"], ["9"], ["7"]],
          req=ZUFALL,
          alt=[c('''
            const geheim = Math.floor(Math.random() * 10) + 1
            const tipp = Number(input("Tipp: "))
            if (tipp === geheim) {
                console.log("treffer")
            } else if (tipp > geheim) {
                console.log("zu groß")
            } else {
                console.log("zu klein")
            }
          ''')],
          falsch=[c('''
            const tipp = Number(input("Tipp: "))
            console.log("treffer")
          ''')]),
        A("Versuche zählen", "Denk dir eine ganze Zahl von 1 bis 10 aus. Lies Tipps, bis der Tipp trifft. Gib danach aus, wie viele Tipps nötig waren, hinter dem Wort Versuche.",
          c('''
            const geheim = Math.floor(Math.random() * 10) + 1
            let versuche = 0
            let tipp = 0
            while (tipp !== geheim) {
                tipp = Number(input("Tipp: "))
                versuche = versuche + 1
            }
            console.log("Versuche:", versuche)
          '''),
          "Jeder Tipp zählt, auch der richtige. Die Schleife endet beim Treffer.",
          ein=[["3", "7"], ["7"], ["9", "8", "7"]],
          req=[WHILE] + ZUFALL,
          falsch=[c('''
            const tipp = Number(input("Tipp: "))
            console.log("Versuche:", tipp)
          ''')]),
        A("Mit Hinweisen", "Denk dir eine ganze Zahl von 1 bis 10 aus. Lies Tipps, bis der Tipp trifft. Bei einem zu kleinen Tipp gib zu klein aus, bei einem zu großen zu groß, beim Treffer treffer. Danach die Anzahl der Tipps hinter dem Wort Versuche.",
          c('''
            const geheim = Math.floor(Math.random() * 10) + 1
            let versuche = 0
            let tipp = 0
            while (tipp !== geheim) {
                tipp = Number(input("Tipp: "))
                versuche = versuche + 1
                if (tipp < geheim) {
                    console.log("zu klein")
                } else if (tipp > geheim) {
                    console.log("zu groß")
                } else {
                    console.log("treffer")
                }
            }
            console.log("Versuche:", versuche)
          '''),
          "Der Hinweis kommt in der Schleife, die Anzahl danach.",
          ein=[["3", "9", "7"], ["7"], ["1", "2", "7"]],
          req=[WHILE] + ZUFALL,
          falsch=[c('''
            const tipp = Number(input("Tipp: "))
            console.log(tipp)
          ''')]),
        A("Fünf Chancen", "Denk dir eine ganze Zahl von 1 bis 100 aus. Der Spieler hat höchstens fünf Tipps. Zu klein und zu groß wie bisher, beim Treffer treffer und danach gewonnen. Sind fünf Tipps vorbei ohne Treffer, gib verloren aus und höre auf.",
          c('''
            const geheim = Math.floor(Math.random() * 100) + 1
            let versuche = 0
            let geschafft = false
            while (versuche < 5 && !geschafft) {
                const tipp = Number(input("Tipp: "))
                versuche = versuche + 1
                if (tipp < geheim) {
                    console.log("zu klein")
                } else if (tipp > geheim) {
                    console.log("zu groß")
                } else {
                    console.log("treffer")
                    geschafft = true
                }
            }
            if (geschafft) {
                console.log("gewonnen")
            } else {
                console.log("verloren")
            }
          '''),
          "Zwei Gründe fürs Aufhören: Treffer oder fünf Tipps.",
          ein=[["50", "70", "63"], ["1", "2", "3", "4", "5"]],
          req=[WHILE] + ZUFALL,
          falsch=[c('''
            console.log("verloren")
          ''')]),
        A("Punkte", "Denk dir eine ganze Zahl von 1 bis 10 aus. Lies Tipps bis zum Treffer. Der erste Tipp gibt 100 Punkte, jeder weitere zieht 20 ab, unter 0 geht es nicht. Gib die Punkte hinter dem Wort Punkte aus.",
          c('''
            const geheim = Math.floor(Math.random() * 10) + 1
            let versuche = 0
            let tipp = 0
            while (tipp !== geheim) {
                tipp = Number(input("Tipp: "))
                versuche = versuche + 1
            }
            const punkte = Math.max(0, 100 - 20 * (versuche - 1))
            console.log("Punkte:", punkte)
          '''),
          "Zuerst die Versuche, dann die Punkte. Unter 0 wird abgeschnitten.",
          ein=[["7"], ["3", "7"], ["1", "2", "3", "4", "5", "6", "7"]],
          req=[WHILE] + ZUFALL,
          falsch=[c('''
            const tipp = Number(input("Tipp: "))
            console.log("Punkte:", tipp)
          ''')]),
        A("Weit oder knapp", "Denk dir eine ganze Zahl von 1 bis 100 aus. Das Programm liest einen Tipp ein. Abstand ab 20 ist weit, darunter knapp. Gib genau eine Zeile aus: weit darunter, knapp darunter, weit darüber, knapp darüber oder treffer.",
          c('''
            const geheim = Math.floor(Math.random() * 100) + 1
            const tipp = Number(input("Tipp: "))
            const abstand = Math.abs(tipp - geheim)
            if (tipp === geheim) {
                console.log("treffer")
            } else if (tipp < geheim && abstand >= 20) {
                console.log("weit darunter")
            } else if (tipp < geheim) {
                console.log("knapp darunter")
            } else if (abstand >= 20) {
                console.log("weit darüber")
            } else {
                console.log("knapp darüber")
            }
          '''),
          "Erst der Abstand, dann die Richtung. 20 gehört zu weit.",
          ein=[["10"], ["50"], ["90"], ["70"], ["63"]],
          req=ZUFALL,
          falsch=[c('''
            const tipp = Number(input("Tipp: "))
            console.log("treffer")
          ''')]),
        A("Ganzes Spiel", "Denk dir eine ganze Zahl von 1 bis 100 aus. Höchstens sechs Tipps. Abstand ab 20 ist weit, sonst knapp, Wörter wie in der Aufgabe davor. Beim Treffer treffer und danach gewonnen in und die Anzahl. Nach sechs Fehlversuchen verloren und die gedachte Zahl, in der Form verloren, es war und die Zahl.",
          c('''
            const geheim = Math.floor(Math.random() * 100) + 1
            let versuche = 0
            let geschafft = false
            while (versuche < 6 && !geschafft) {
                const tipp = Number(input("Tipp: "))
                versuche = versuche + 1
                const abstand = Math.abs(tipp - geheim)
                if (tipp === geheim) {
                    console.log("treffer")
                    geschafft = true
                } else if (tipp < geheim && abstand >= 20) {
                    console.log("weit darunter")
                } else if (tipp < geheim) {
                    console.log("knapp darunter")
                } else if (abstand >= 20) {
                    console.log("weit darüber")
                } else {
                    console.log("knapp darüber")
                }
            }
            if (geschafft) {
                console.log("gewonnen in", versuche)
            } else {
                console.log("verloren, es war", geheim)
            }
          '''),
          "Dieselbe Einordnung wie vorher, dazu ein Limit und ein Schlusssatz.",
          ein=[["63"], ["60", "63"], ["1", "2", "3", "4", "5", "6"]],
          req=[WHILE] + ZUFALL,
          falsch=[c('''
            console.log("verloren, es war", 0)
          ''')]),
    ]))

GLOSSARY += [
    begriff("Würfelwurf", "Ganze Zufallszahl von 1 bis 6. In JSLab ist der erste Wurf immer derselbe.", "Math.floor(Math.random() * 6) + 1"),
]

LESSONS.append(lektion(
    "l27", "Projekt: Einkaufsliste", 5,
    "Eine Liste, die wächst, schrumpft und am Ende sagt, was sie kostet.",
    """
## Befehle
Namen sind ein Wort. Preise sind Zahlen. Eine Zeile `plus Milch 1.5` hängt etwas an, `weg 1` entfernt den Eintrag mit der Nummer 1, `liste` zeigt alles, `summe` zeigt den Preis, `ende` hört auf.

Preise werden mit zwei Nachkommastellen ausgegeben. Gespeichert wird in `einkauf.txt`, wenn die Aufgabe eine Datei verlangt.
""",
    'const liste = [{ name: "Milch", preis: 1.5 }, { name: "Brot", preis: 2 }]\nlet summe = 0\nfor (const eintrag of liste) {\n    summe = summe + eintrag.preis\n}\nconsole.log("Summe:", summe.toFixed(2))\n',
    "Ein Eintrag ist ein Objekt mit Name und Preis. ende beendet die Befehle.",
    [
        Q("Welche Nummer hat der erste Eintrag in der Anzeige?", ["0", "1", "2", "es gibt keine Nummern"], 1,
          "Angezeigt wird bei 1, gespeichert wird intern bei 0."),
        Q("Was macht ende?", ["löscht die Liste", "beendet die Befehlsschleife", "speichert automatisch", "addiert 1"], 1,
          "Danach kommt die Schlussausgabe, falls die Aufgabe eine hat."),
        Q("Wie viele Nachkommastellen haben Preise in der Ausgabe?", ["keine", "eine", "zwei", "drei"], 2,
          "toFixed(2) schreibt zum Beispiel 1.50."),
    ],
    [
        A("Kleine Liste", "Lege Milch zu 1.5, Brot zu 2 und Käse zu 3 an. Gib jeden Posten in einer Zeile aus: Nummer ab 1, Name, Preis mit zwei Nachkommastellen. Danach die Summe hinter dem Wort Summe.",
          c('''
            const liste = [
                { name: "Milch", preis: 1.5 },
                { name: "Brot", preis: 2 },
                { name: "Käse", preis: 3 },
            ]
            let summe = 0
            for (let i = 0; i < liste.length; i = i + 1) {
                summe = summe + liste[i].preis
                console.log((i + 1) + ". " + liste[i].name + " " + liste[i].preis.toFixed(2))
            }
            console.log("Summe:", summe.toFixed(2))
          '''),
          "Die Anzeigenummer ist eins größer als die Position. Die Summe läuft nebenher.",
          req=[LISTE, FOR, OHNE("6.50")],
          alt=[c('''
            const liste = [
                { name: "Milch", preis: 1.5 },
                { name: "Brot", preis: 2 },
                { name: "Käse", preis: 3 },
            ]
            let summe = 0
            let nr = 1
            for (const eintrag of liste) {
                summe = summe + eintrag.preis
                console.log(nr + ". " + eintrag.name + " " + eintrag.preis.toFixed(2))
                nr = nr + 1
            }
            console.log("Summe:", summe.toFixed(2))
          ''')],
          falsch=[c('''
            console.log("leer")
          ''')]),
        A("Bis ende addieren", "Das Programm liest Zeilen bis ende. Jede andere Zeile ist ein Name, ein Leerzeichen und ein Preis. Gib danach die Anzahl der Posten und die Summe mit zwei Nachkommastellen aus.",
          c('''
            const liste = []
            let zeile = input("Posten: ")
            while (zeile !== "ende") {
                const teile = zeile.split(" ")
                liste.push({ name: teile[0], preis: Number(teile[1]) })
                zeile = input("Posten: ")
            }
            let summe = 0
            for (const eintrag of liste) {
                summe = summe + eintrag.preis
            }
            console.log("Anzahl:", liste.length)
            console.log("Summe:", summe.toFixed(2))
          '''),
          "ende selbst ist kein Posten. Zwei ist ein glatter Preis und wird mit zwei Stellen geschrieben.",
          ein=[["Milch 1.5", "Brot 2", "ende"], ["Saft 1", "ende"], ["ende"]],
          req=[WHILE, LISTE],
          falsch=[c('''
            const zeile = input("Posten: ")
            console.log("Anzahl:", 1)
            console.log("Summe:", "0.00")
          ''')]),
        A("Einen streichen", "Die Liste enthält Milch, Brot und Käse. Das Programm liest eine Nummer ab 1 ein und entfernt diesen Posten. Gib die übrigen Namen aus, jeder in einer Zeile, in der alten Reihenfolge.",
          c('''
            const liste = ["Milch", "Brot", "Käse"]
            const nummer = Number(input("Nummer: "))
            liste.splice(nummer - 1, 1)
            for (const name of liste) {
                console.log(name)
            }
          '''),
          "Die angezeigte Nummer ist eins größer als die Position in der Liste.",
          ein=[["2"], ["1"], ["3"]],
          req=[LISTE],
          falsch=[c('''
            console.log("Milch")
            console.log("Brot")
            console.log("Käse")
          ''')]),
        A("Ein Befehl", "Die Liste enthält Milch zu 1.5, Brot zu 2 und Käse zu 3. Das Programm liest einen Befehl ein: liste, summe oder anzahl. liste gibt die Namen aus, summe den Gesamtpreis mit zwei Stellen, anzahl die Anzahl.",
          c('''
            const liste = [
                { name: "Milch", preis: 1.5 },
                { name: "Brot", preis: 2 },
                { name: "Käse", preis: 3 },
            ]
            const befehl = input("Befehl: ")
            if (befehl === "liste") {
                for (const eintrag of liste) {
                    console.log(eintrag.name)
                }
            } else if (befehl === "summe") {
                let summe = 0
                for (const eintrag of liste) {
                    summe = summe + eintrag.preis
                }
                console.log("Summe:", summe.toFixed(2))
            } else if (befehl === "anzahl") {
                console.log("Anzahl:", liste.length)
            }
          '''),
          "Drei Befehle, drei Wege. Die Liste steht schon fest.",
          ein=[["liste"], ["summe"], ["anzahl"]],
          req=[LISTE],
          falsch=[c('''
            console.log(input("Befehl: "))
          ''')]),
        A("Einen dazunehmen", "Die Liste beginnt mit Milch. Das Programm liest einen weiteren Namen ein und hängt ihn an. Gib danach alle Namen aus, jeder in einer Zeile.",
          c('''
            const liste = ["Milch"]
            liste.push(input("Name: "))
            for (const name of liste) {
                console.log(name)
            }
          '''),
          "Erst anhängen, dann die ganze Liste zeigen.",
          ein=[["Brot"], ["Käse"]],
          req=[LISTE],
          falsch=[c('''
            console.log(input("Name: "))
          ''')]),
        A("Menü", "Lies Befehle, bis ende kommt. plus, dann ein Name, dann ein Preis hängt einen Posten an. liste zeigt die Namen. summe zeigt den Gesamtpreis mit zwei Stellen. Andere Wörter erzeugen keine Zeile.",
          c('''
            const liste = []
            let befehl = input("Befehl: ")
            while (befehl !== "ende") {
                const teile = befehl.split(" ")
                if (teile[0] === "plus") {
                    liste.push({ name: teile[1], preis: Number(teile[2]) })
                } else if (teile[0] === "liste") {
                    for (const eintrag of liste) {
                        console.log(eintrag.name)
                    }
                } else if (teile[0] === "summe") {
                    let summe = 0
                    for (const eintrag of liste) {
                        summe = summe + eintrag.preis
                    }
                    console.log("Summe:", summe.toFixed(2))
                }
                befehl = input("Befehl: ")
            }
          '''),
          "Die Zeile am Leerzeichen zerlegen. Der erste Teil ist der Befehl.",
          ein=[["plus Milch 1.5", "plus Brot 2", "liste", "summe", "ende"], ["summe", "ende"], ["plus Saft 1", "summe", "ende"]],
          req=[WHILE, LISTE],
          alt=[c('''
            const liste = []
            let befehl = input("Befehl: ")
            while (befehl !== "ende") {
                const teile = befehl.split(" ")
                if (teile[0] === "plus") {
                    liste.push({ preis: Number(teile[2]), name: teile[1] })
                } else if (teile[0] === "summe") {
                    let summe = 0
                    for (const eintrag of liste) {
                        summe = summe + eintrag.preis
                    }
                    console.log("Summe:", summe.toFixed(2))
                } else if (teile[0] === "liste") {
                    for (const eintrag of liste) {
                        console.log(eintrag.name)
                    }
                }
                befehl = input("Befehl: ")
            }
          ''')],
          falsch=[c('''
            console.log(input("Befehl: "))
          ''')]),
        A("In die Datei", "Lies Posten als Name und Preis, bis ende kommt. Schreib sie in einkauf.txt, jeder Posten in einer Zeile, Preis mit zwei Stellen. Lies die Datei danach und gib die Zeilen nummeriert aus, beginnend bei 1. Zum Schluss die Summe hinter dem Wort Summe.",
          c('''
            const fs = require("fs")
            const liste = []
            let zeile = input("Posten: ")
            while (zeile !== "ende") {
                const teile = zeile.split(" ")
                liste.push({ name: teile[0], preis: Number(teile[1]) })
                zeile = input("Posten: ")
            }
            const zeilen = []
            let summe = 0
            for (const eintrag of liste) {
                zeilen.push(eintrag.name + " " + eintrag.preis.toFixed(2))
                summe = summe + eintrag.preis
            }
            fs.writeFileSync("einkauf.txt", zeilen.join("\\n"))
            const zurueck = fs.readFileSync("einkauf.txt", "utf8").split("\\n")
            for (let i = 0; i < zurueck.length; i = i + 1) {
                console.log((i + 1) + ". " + zurueck[i])
            }
            console.log("Summe:", summe.toFixed(2))
          '''),
          "Erst sammeln, dann die Datei schreiben, dann genau diese Datei wieder lesen.",
          ein=[["Brot 2", "ende"], ["Milch 1.5", "Käse 3", "ende"]],
          req=[WHILE, IMPORT, DATEI],
          falsch=[c('''
            const zeile = input("Posten: ")
            console.log(zeile)
          ''')]),
        A("Liste mit Entfernen", "Lies Befehle bis ende. plus Name Preis hängt an. weg und eine Nummer ab 1 entfernt den Posten, eine falsche Nummer gibt geht nicht aus. liste zeigt die Namen. summe zeigt den Gesamtpreis mit zwei Stellen.",
          c('''
            const liste = []
            let befehl = input("Befehl: ")
            while (befehl !== "ende") {
                const teile = befehl.split(" ")
                if (teile[0] === "plus") {
                    liste.push({ name: teile[1], preis: Number(teile[2]) })
                } else if (teile[0] === "weg") {
                    const index = Number(teile[1]) - 1
                    if (index < 0 || index >= liste.length) {
                        console.log("geht nicht")
                    } else {
                        liste.splice(index, 1)
                    }
                } else if (teile[0] === "liste") {
                    for (const eintrag of liste) {
                        console.log(eintrag.name)
                    }
                } else if (teile[0] === "summe") {
                    let summe = 0
                    for (const eintrag of liste) {
                        summe = summe + eintrag.preis
                    }
                    console.log("Summe:", summe.toFixed(2))
                }
                befehl = input("Befehl: ")
            }
          '''),
          "Die Nummer in der Anzeige ist eins größer als die Position. Eine leere Liste lässt sich nicht kürzen.",
          ein=[["plus Milch 1.5", "plus Brot 2", "weg 1", "liste", "summe", "ende"], ["plus Saft 1", "plus Tee 2", "liste", "ende"], ["summe", "ende"], ["weg 1", "ende"]],
          req=[WHILE, LISTE],
          falsch=[c('''
            console.log("geht nicht")
          ''')]),
    ]))

GLOSSARY += [
    begriff("splice", "Entfernt Einträge aus einem Array. Die Position beginnt bei 0.", "liste.splice(0, 1)"),
]
