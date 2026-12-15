# Freie Aufgaben (Reiter „Freie Aufgaben“), nach Schwierigkeit.
# Eigene deutsche Formulierungen. Erwartete Ausgaben erzeugt kurs.py durch echtes Ausführen.
from baukasten import A, R, OHNE, FOR, LISTE, DICT, MENGE, DEF, RUECKGABE, KLASSE, VERERBUNG, IMPORT, DATEI, TRY, COMPREHENSION, WHILE, c

LEICHT, MITTEL, SCHWER = [], [], []


def F(liste, prefix, thema, titel, text, loesung, tipp, **kw):
    a = A(titel, text, loesung, tipp, thema=thema, **kw)
    a["id"] = f"{prefix}{len(liste) + 1:02d}"
    liste.append(a)


def L(*a, **k): F(LEICHT, "fl", *a, **k)
def M(*a, **k): F(MITTEL, "fm", *a, **k)
def S(*a, **k): F(SCHWER, "fs", *a, **k)


# ================================================================ Leicht
L("Ausgabe", "Haus aus Zeichen",
  "Zeichne dieses kleine Haus Zeile für Zeile in die Konsole. Die Schrägstriche sollen genauso sitzen wie in der Vorlage.",
  c('''
    console.log("  /\\\\")
    console.log(" /  \\\\")
    console.log("/____\\\\")
    console.log("|    |")
    console.log("|_[]_|")
  '''),
  "Ein rückwärts geneigter Strich im Text wird verdoppelt, damit er als normales Zeichen ankommt.",
  falsch=[c('console.log("Haus")\n')])

L("Eingabe und Rechnen", "Blick in die Zukunft",
  "Das Programm liest ein Geburtsjahr ein und sagt, wie alt die Person im Jahr 2030 wird.",
  c('''
    const jahr = Number(input("Geburtsjahr: "))
    console.log("Im Jahr 2030 wirst du " + (2030 - jahr) + ".")
  '''),
  "Aus dem eingetippten Text wird erst eine Zahl, danach ziehst du das Jahr ab.",
  ein=[["2010"], ["1985"], ["2024"]],
  falsch=[c('''
    const jahr = Number(input("Geburtsjahr: "))
    console.log("Im Jahr 2030 wirst du " + (2020 - jahr) + ".")
  ''')])

L("Rechnen", "Pizza für alle",
  "Eine Pizza hat 8 Stücke. Das Programm liest die Anzahl der Pizzen und dann die Anzahl der Personen ein. Alle bekommen gleich viele ganze Stücke, der Rest bleibt übrig.",
  c('''
    const pizzen = Number(input("Pizzen: "))
    const personen = Number(input("Personen: "))
    const stuecke = pizzen * 8
    console.log("Pro Person:", Math.floor(stuecke / personen))
    console.log("Übrig:", stuecke % personen)
  '''),
  "Erst alle Stücke zusammenzählen, dann gerecht teilen. Was nicht aufgeht, ist der Rest.",
  ein=[["3", "10"], ["4", "8"], ["1", "3"]],
  alt=[c('''
    const p = Number(input("Pizzen: "))
    const n = Number(input("Personen: "))
    const alle = 8 * p
    const pro = (alle - (alle % n)) / n
    console.log("Pro Person:", pro)
    console.log("Übrig:", alle % n)
  ''')],
  falsch=[c('''
    const pizzen = Number(input("Pizzen: "))
    const personen = Number(input("Personen: "))
    console.log("Pro Person:", pizzen)
    console.log("Übrig:", personen)
  ''')])

L("Entscheidungen", "Achterbahn",
  "Mitfahren darf, wer mindestens 140 cm groß und mindestens 10 Jahre alt ist. Das Programm liest Größe in cm und Alter ein. Ist beides erfüllt, kommt Viel Spaß! Sonst nennt es den ersten Grund: zuerst die Größe (Leider zu klein.), dann das Alter (Leider zu jung.).",
  c('''
    const groesse = Number(input("Größe in cm: "))
    const alter = Number(input("Alter: "))
    if (groesse < 140) console.log("Leider zu klein.")
    else if (alter < 10) console.log("Leider zu jung.")
    else console.log("Viel Spaß!")
  '''),
  "Prüfe die beiden Grenzen in der genannten Reihenfolge.",
  ein=[["150", "12"], ["130", "12"], ["145", "8"], ["120", "7"], ["140", "10"]],
  falsch=[c('''
    console.log("Leider zu jung.")
  ''')])

L("Schleifen", "Sternenreihe",
  "Das Programm liest eine Anzahl ein und gibt so viele Sterne in einer einzigen Zeile aus, links und rechts eingerahmt von je einem senkrechten Strich.",
  c('''
    const n = Number(input("Anzahl: "))
    let sterne = ""
    for (let i = 0; i < n; i = i + 1) sterne = sterne + "*"
    console.log("|" + sterne + "|")
  '''),
  "Baue die Zeile Stern für Stern und setze danach die beiden Striche darum.",
  ein=[["5"], ["1"], ["12"]],
  req=[FOR],
  falsch=[c('''
    const n = Number(input("Anzahl: "))
    console.log("|" + n + "|")
  ''')])

L("Rechnen", "Parkhaus",
  "Im Parkhaus kostet die erste angefangene Stunde 2 Euro, jede weitere 1.50 Euro. Mehr als 10 Euro am Tag kostet es nie. Das Programm liest die Parkdauer in ganzen Stunden (mindestens 1) ein und gibt die Gebühr mit zwei Nachkommastellen aus.",
  c('''
    const stunden = Number(input("Stunden: "))
    let preis = 2 + (stunden - 1) * 1.5
    if (preis > 10) preis = 10
    console.log("Parkgebühr: " + preis.toFixed(2) + " Euro")
  '''),
  "Rechne den Preis aus und deckele ihn danach bei dem Tageshöchstbetrag.",
  ein=[["1"], ["3"], ["6"], ["7"], ["24"]],
  falsch=[c('''
    const stunden = Number(input("Stunden: "))
    console.log("Parkgebühr: " + stunden.toFixed(2) + " Euro")
  ''')])

L("Entscheidungen", "Teilbar durch 3?",
  "Eine Zahl ist durch 3 teilbar, wenn beim Teilen kein Rest bleibt. Das Programm liest eine ganze Zahl ein und sagt, ob sie durch 3 teilbar ist.",
  c('''
    const zahl = Number(input("Zahl: "))
    if (zahl % 3 === 0) console.log(zahl + " ist durch 3 teilbar.")
    else console.log(zahl + " ist nicht durch 3 teilbar.")
  '''),
  "Schau auf den Rest, der beim Teilen übrig bleibt.",
  ein=[["9"], ["10"], ["0"], ["-6"]],
  falsch=[c('''
    const zahl = Number(input("Zahl: "))
    console.log(zahl + " ist durch 3 teilbar.")
  ''')])

L("Schleifen", "Einmaleins-Reihe",
  "Das Programm liest eine ganze Zahl n ein. Zuerst kommt eine Zeile Reihe und danach n. Darunter stehen die zehn Zeilen von 1 mal n bis 10 mal n, zum Beispiel in der Form 1 x 3 = 3.",
  c('''
    const n = Number(input("Zahl: "))
    console.log("Reihe", n)
    for (let i = 1; i <= 10; i = i + 1) {
        console.log(i + " x " + n + " = " + (i * n))
    }
  '''),
  "Ein Zähler von 1 bis 10, das Produkt jeweils neu ausgerechnet.",
  ein=[["3"], ["12"]],
  req=[FOR],
  falsch=[c('''
    const n = Number(input("Zahl: "))
    console.log("Reihe", n)
    console.log("fertig")
  ''')])

L("Texte", "Wortlänge",
  "Das Programm liest ein Wort ein. Bis 4 Zeichen ist es kurz, bis 8 Zeichen mittel, ab 9 Zeichen lang. Ausgegeben wird zum Beispiel Haus ist kurz (4 Zeichen).",
  c('''
    const wort = input("Wort: ")
    const n = wort.length
    let art = "lang"
    if (n <= 4) art = "kurz"
    else if (n <= 8) art = "mittel"
    console.log(wort + " ist " + art + " (" + n + " Zeichen).")
  '''),
  "Erst die Länge bestimmen, dann die beiden Grenzen prüfen.",
  ein=[["Haus"], ["Garten"], ["Fahrradschloss"], ["Ei"]],
  falsch=[c('''
    const wort = input("Wort: ")
    console.log(wort + " ist kurz (0 Zeichen).")
  ''')])

L("Texte", "Passwort-Stärke",
  "Das Programm liest ein Passwort ein. Unter 8 Zeichen ist es schwach. Ab 8 Zeichen ohne Ziffer ist es mittel. Ab 8 Zeichen mit mindestens einer Ziffer ist es stark.",
  c('''
    const pw = input("Passwort: ")
    let hatZiffer = false
    for (const z of pw) {
        if (z >= "0" && z <= "9") hatZiffer = true
    }
    if (pw.length < 8) console.log("Stärke: schwach")
    else if (!hatZiffer) console.log("Stärke: mittel")
    else console.log("Stärke: stark")
  '''),
  "Für die Ziffer schaust du jedes Zeichen einzeln an.",
  ein=[["abc1"], ["sonnenschein"], ["sonne2026"]],
  req=[FOR],
  alt=[c('''
    const p = input("Passwort: ")
    const treffer = p.split("").filter(function (z) { return z >= "0" && z <= "9" })
    if (p.length < 8) console.log("Stärke: schwach")
    else if (treffer.length === 0) console.log("Stärke: mittel")
    else console.log("Stärke: stark")
  ''')],
  falsch=[c('''
    console.log("Stärke: stark")
  ''')])

L("Entscheidungen", "Tagesgruß",
  "Das Programm liest die volle Stunde von 0 bis 23 ein. Von 5 bis 10 Uhr kommt Guten Morgen! Von 11 bis 17 Uhr kommt Guten Tag! Von 18 bis 22 Uhr kommt Guten Abend! Sonst kommt Gute Nacht!",
  c('''
    const h = Number(input("Stunde: "))
    if (h >= 5 && h <= 10) console.log("Guten Morgen!")
    else if (h >= 11 && h <= 17) console.log("Guten Tag!")
    else if (h >= 18 && h <= 22) console.log("Guten Abend!")
    else console.log("Gute Nacht!")
  '''),
  "Vier Zeitbereiche. Der letzte fängt alles auf, was übrig bleibt.",
  ein=[["7"], ["11"], ["22"], ["23"], ["3"]],
  falsch=[c('console.log("Guten Morgen!")\n')])

L("Schleifen", "Gerade Zahlen",
  "Das Programm liest eine Zahl n ab 2 ein. Zuerst eine Zeile Bis und danach n. In der nächsten Zeile alle geraden Zahlen von 2 bis n, mit Leerzeichen dazwischen. Ist n ungerade, endet die Zeile bei der größten geraden Zahl darunter.",
  c('''
    const n = Number(input("n: "))
    const teile = []
    for (let i = 2; i <= n; i = i + 2) teile.push(String(i))
    console.log("Bis", n)
    console.log(teile.join(" "))
  '''),
  "Zähle in Zweierschritten. Das Ende gehört dazu, wenn es gerade ist.",
  ein=[["10"], ["7"], ["2"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const n = Number(input("n: "))
    console.log("Bis", n)
    console.log("keine")
  ''')])

L("Texte", "Zahlen-Palindrom",
  "Eine Zahl ist ein Palindrom, wenn sie vorwärts und rückwärts gleich gelesen wird, wie 12321. Das Programm liest eine Zahl als Text ein und sagt, ob sie ein Palindrom ist.",
  c('''
    const z = input("Zahl: ")
    let rueck = ""
    for (const c of z) rueck = c + rueck
    if (z === rueck) console.log(z + " Palindrom ja")
    else console.log(z + " Palindrom nein")
  '''),
  "Baue die Umkehrung Zeichen für Zeichen und vergleiche sie mit dem Original.",
  ein=[["12321"], ["1234"], ["7"], ["1001"]],
  req=[FOR],
  falsch=[c('''
    const z = input("Zahl: ")
    console.log(z + " Palindrom nein")
  ''')])

L("Rechnen", "Body-Mass-Index",
  "Der BMI ist das Gewicht in kg geteilt durch die Größe in Metern zum Quadrat. Das Programm liest Gewicht und Größe ein, gibt den BMI mit einer Nachkommastelle aus und ordnet ihn ein: unter 18.5 Untergewicht, unter 25 Normalgewicht, sonst Übergewicht.",
  c('''
    const gewicht = Number(input("Gewicht in kg: "))
    const groesse = Number(input("Größe in m: "))
    const bmi = gewicht / (groesse * groesse)
    console.log("BMI: " + bmi.toFixed(1))
    if (bmi < 18.5) console.log("Untergewicht")
    else if (bmi < 25) console.log("Normalgewicht")
    else console.log("Übergewicht")
  '''),
  "Erst rechnen, dann die beiden Grenzen prüfen. Gerundet wird nur bei der Ausgabe.",
  ein=[["70", "1.75"], ["50", "1.80"], ["95", "1.70"]],
  falsch=[c('''
    console.log("BMI: 0.0")
    console.log("Untergewicht")
  ''')])

L("Rechnen", "Tankrechner",
  "Das Programm liest die Strecke in km, den Verbrauch in Litern je 100 km und den Literpreis ein. Es gibt den Spritbedarf mit einer und die Kosten mit zwei Nachkommastellen aus.",
  c('''
    const km = Number(input("Strecke: "))
    const verbrauch = Number(input("Verbrauch: "))
    const preis = Number(input("Literpreis: "))
    const liter = km / 100 * verbrauch
    console.log("Benötigt: " + liter.toFixed(1) + " Liter")
    console.log("Kosten: " + (liter * preis).toFixed(2) + " Euro")
  '''),
  "Wie viele Abschnitte zu 100 km sind es? Daraus ergibt sich der Bedarf, und daraus die Kosten.",
  ein=[["200", "5", "2"], ["100", "8", "1.5"], ["50", "6", "2"]],
  falsch=[c('''
    const km = Number(input("Strecke: "))
    console.log("Benötigt: " + km.toFixed(1) + " Liter")
    console.log("Kosten: 0.00 Euro")
  ''')])

L("Rechnen", "Wechselgeld",
  "Das Programm liest einen Betrag in Cent ein und zerlegt ihn in möglichst wenige Münzen: 200, 100, 50, 20, 10, 5, 2 und 1 Cent. Ausgegeben werden nur Münzen, die vorkommen, die größte zuerst, zum Beispiel 1 x 50 Cent. Zum Schluss steht, wie viele Münzen es insgesamt sind. Die erste Zeile nennt den Betrag.",
  c('''
    let betrag = Number(input("Cent: "))
    const start = betrag
    let gesamt = 0
    console.log("Betrag", start)
    for (const muenze of [200, 100, 50, 20, 10, 5, 2, 1]) {
        const anzahl = Math.floor(betrag / muenze)
        if (anzahl > 0) console.log(anzahl + " x " + muenze + " Cent")
        gesamt = gesamt + anzahl
        betrag = betrag % muenze
    }
    console.log("Münzen insgesamt:", gesamt)
  '''),
  "Fang bei der größten Münze an. Wie oft passt sie? Mit dem Rest geht es zur nächsten.",
  ein=[["388"], ["5"], ["200"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const betrag = Number(input("Cent: "))
    console.log("Betrag", betrag)
    console.log("Münzen insgesamt: 0")
  ''')])

L("Schleifen", "Temperatur-Tabelle",
  "Gib eine Tabelle aus, die 0, 20, 40, 60, 80 und 100 Grad Celsius in Fahrenheit umrechnet. Fahrenheit ist Celsius mal 9 durch 5, plus 32.",
  c('''
    for (let grad = 0; grad <= 100; grad = grad + 20) {
        const f = grad * 9 / 5 + 32
        console.log(grad + " °C = " + f + " °F")
    }
  '''),
  "Die Celsius-Werte steigen immer um denselben Schritt. Die Formel steht in der Aufgabe.",
  req=[FOR, OHNE("212")],
  falsch=[c('''
    console.log("0 °C = 32 °F")
  ''')])

L("Texte", "Initialen",
  "Das Programm liest einen Namen aus einem oder mehreren Wörtern ein und gibt die Initialen aus: der erste Buchstabe jedes Wortes als Großbuchstabe, danach ein Punkt, die Teile mit Leerzeichen dazwischen.",
  c('''
    const teile = input("Name: ").split(" ")
    const aus = []
    for (const t of teile) aus.push(t.slice(0, 1).toUpperCase() + ".")
    console.log(aus.join(" "))
  '''),
  "Zerlege den Namen an den Leerzeichen und nimm von jedem Wort das erste Zeichen.",
  ein=[["Max Moritz Mustermann"], ["Anna Lena"], ["cher"]],
  req=[FOR],
  falsch=[c('''
    const name = input("Name: ")
    console.log(name)
  ''')])

L("Listen", "Notenschnitt einer Zeile",
  "Das Programm liest eine Zeile mit Noten ein, ganze Zahlen von 1 bis 6, mit Leerzeichen dazwischen. Es gibt den Durchschnitt mit zwei Nachkommastellen aus und danach bestanden, wenn er höchstens 4 ist, sonst nicht bestanden.",
  c('''
    const noten = input("Noten: ").split(" ").map(function (t) { return Number(t) })
    let summe = 0
    for (const n of noten) summe = summe + n
    const schnitt = summe / noten.length
    console.log("Durchschnitt: " + schnitt.toFixed(2))
    if (schnitt <= 4) console.log("bestanden")
    else console.log("nicht bestanden")
  '''),
  "Erst jede Note zur Summe legen, dann durch die Anzahl teilen.",
  ein=[["2 3 1 4"], ["5 5 4"], ["4 4 4"]],
  req=[FOR],
  falsch=[c('''
    console.log("Durchschnitt: 1.00")
    console.log("bestanden")
  ''')])

L("Entscheidungen", "Rabattaktion",
  "Ab 50 Euro Einkaufswert gibt es 5 Prozent Rabatt, ab 100 Euro 10 Prozent. Darunter gibt es keinen Rabatt. Das Programm liest den Einkaufswert ein und gibt den Rabatt und den zu zahlenden Betrag mit zwei Nachkommastellen aus.",
  c('''
    const wert = Number(input("Einkaufswert: "))
    let prozent = 0
    if (wert >= 100) prozent = 10
    else if (wert >= 50) prozent = 5
    const rabatt = wert * prozent / 100
    console.log("Rabatt: " + rabatt.toFixed(2) + " Euro")
    console.log("Zu zahlen: " + (wert - rabatt).toFixed(2) + " Euro")
  '''),
  "Erst den passenden Prozentsatz suchen, die höhere Grenze zuerst. Danach rechnen.",
  ein=[["105"], ["50"], ["40"]],
  falsch=[c('''
    const wert = Number(input("Einkaufswert: "))
    console.log("Rabatt: 0.00 Euro")
    console.log("Zu zahlen: " + wert.toFixed(2) + " Euro")
  ''')])

L("Schleifen", "Quersumme",
  "Das Programm liest eine ganze Zahl ab 0 als Text ein und gibt die Summe ihrer Ziffern aus.",
  c('''
    const text = input("Zahl: ")
    let summe = 0
    for (const z of text) summe = summe + Number(z)
    console.log("Quersumme:", summe)
  '''),
  "Geh Ziffer für Ziffer durch und lege jede zur Summe.",
  ein=[["2026"], ["7"], ["999"]],
  req=[FOR],
  falsch=[c('''
    const text = input("Zahl: ")
    console.log("Quersumme:", text)
  ''')])

L("Texte", "Vokale zählen",
  "Das Programm liest ein Wort ein und zählt die Vokale a, e, i, o, u, groß und klein. Die Ausgabe nennt das Wort und die Anzahl.",
  c('''
    const wort = input("Wort: ")
    let n = 0
    for (const z of wort) {
        if ("aeiouAEIOU".includes(z)) n = n + 1
    }
    console.log(wort + ": " + n)
  '''),
  "Für jedes Zeichen prüfst du, ob es in der Vokalliste steht.",
  ein=[["Auto"], ["Brrm"], ["Eis"], ["Haus"]],
  req=[FOR],
  falsch=[c('''
    const wort = input("Wort: ")
    console.log(wort + ": 0")
  ''')])

L("Rechnen", "Stunden und Minuten",
  "Das Programm liest eine Anzahl Minuten ein, mindestens 0, und rechnet sie in Stunden und restliche Minuten um.",
  c('''
    const minuten = Number(input("Minuten: "))
    const stunden = Math.floor(minuten / 60)
    const rest = minuten % 60
    console.log(stunden + " Stunden und " + rest + " Minuten")
  '''),
  "Wie oft passt eine Stunde in die Minuten? Der Rest sind die Minuten danach.",
  ein=[["180"], ["200"], ["45"]],
  falsch=[c('''
    const minuten = Number(input("Minuten: "))
    console.log(minuten + " Stunden und 0 Minuten")
  ''')])

L("Entscheidungen", "Vorzeichen",
  "Das Programm liest eine ganze Zahl ein. Positive Zahlen sind positiv, negative negativ, die Null ist die Null.",
  c('''
    const zahl = Number(input("Zahl: "))
    if (zahl > 0) console.log("Zahl ist positiv")
    else if (zahl < 0) console.log("Zahl ist negativ")
    else console.log("Zahl ist null")
  '''),
  "Drei Fälle: größer als null, kleiner als null, und genau null.",
  ein=[["5"], ["-3"], ["0"]],
  falsch=[c('console.log("Zahl ist positiv")\n')])

L("Rechnen", "Rechteck",
  "Das Programm liest Breite und Höhe ein, beides ganze Zahlen. Es gibt Fläche und Umfang aus. Die Fläche ist Breite mal Höhe, der Umfang ist zweimal Breite plus zweimal Höhe.",
  c('''
    const b = Number(input("Breite: "))
    const h = Number(input("Höhe: "))
    console.log("Fläche:", b * h)
    console.log("Umfang:", 2 * b + 2 * h)
  '''),
  "Fläche und Umfang sind zwei getrennte Rechnungen aus denselben beiden Maßen.",
  ein=[["4", "7"], ["1", "1"], ["5", "2"]],
  falsch=[c('''
    const b = Number(input("Breite: "))
    const h = Number(input("Höhe: "))
    console.log("Fläche:", b)
    console.log("Umfang:", h)
  ''')])


# ================================================================ Mittel
M("Schleifen", "FizzBuzz",
  "Das Programm liest eine Zahl n ab 1 ein. Zuerst eine Zeile Bis und danach n. Darunter die Zahlen von 1 bis n, jede in einer Zeile. Ist eine Zahl durch 3 und durch 5 teilbar, steht dort FizzBuzz. Nur durch 3: Fizz. Nur durch 5: Buzz. Sonst die Zahl selbst.",
  c('''
    const n = Number(input("n: "))
    console.log("Bis", n)
    for (let i = 1; i <= n; i = i + 1) {
        if (i % 15 === 0) console.log("FizzBuzz")
        else if (i % 3 === 0) console.log("Fizz")
        else if (i % 5 === 0) console.log("Buzz")
        else console.log(i)
    }
  '''),
  "Prüfe zuerst den Fall, der durch beide Zahlen teilbar ist, danach die einzelnen Fälle.",
  ein=[["5"], ["15"]],
  req=[FOR],
  falsch=[c('''
    const n = Number(input("n: "))
    console.log("Bis", n)
    console.log("fertig")
  ''')])

M("Schleifen", "Schritte bis 1",
  "Das Programm liest eine Startzahl ab 1 ein. Solange die Zahl nicht 1 ist, wird eine gerade Zahl halbiert und eine ungerade Zahl verdreifacht und um eins erhöht. Ausgegeben wird, wie viele solche Schritte bis zur 1 nötig sind.",
  c('''
    let n = Number(input("Start: "))
    let schritte = 0
    while (n !== 1) {
        if (n % 2 === 0) n = n / 2
        else n = n * 3 + 1
        schritte = schritte + 1
    }
    console.log("Schritte:", schritte)
  '''),
  "Zähle bei jedem Halbieren und bei jedem Verdreifachen einen Schritt mit.",
  ein=[["6"], ["1"], ["3"]],
  req=[WHILE],
  falsch=[c('''
    const n = Number(input("Start: "))
    console.log("Schritte:", n)
  ''')])

M("Texte", "Buchstaben verschieben",
  "Das Programm liest einen Text aus Großbuchstaben und danach eine Schrittweite ab 0 ein. Jeder Buchstabe rückt um so viele Stellen im Alphabet vor. Nach Z geht es bei A weiter. Die Ausgabe beginnt mit Geheim.",
  c('''
    const text = input("Text: ")
    const schritt = Number(input("Schritt: "))
    let aus = ""
    for (const z of text) {
        const stelle = z.charCodeAt(0) - 65
        const neu = (stelle + schritt) % 26
        aus = aus + String.fromCharCode(neu + 65)
    }
    console.log("Geheim:", aus)
  '''),
  "Aus der Stelle im Alphabet wird eine neue Stelle. Nach dem letzten Buchstaben fängst du vorn an.",
  ein=[["HALLO", "1"], ["ZOO", "1"], ["ABC", "0"]],
  req=[FOR],
  falsch=[c('''
    const text = input("Text: ")
    input("Schritt: ")
    console.log("Geheim:", text)
  ''')])

M("Texte", "Buchstabe zählen",
  "Das Programm liest ein Wort und danach einen Buchstaben ein und zählt, wie oft dieser Buchstabe vorkommt. Groß und klein sind verschieden. Die Ausgabe nennt den gesuchten Buchstaben und die Anzahl.",
  c('''
    const wort = input("Wort: ")
    const such = input("Buchstabe: ")
    let n = 0
    for (const z of wort) {
        if (z === such) n = n + 1
    }
    console.log(such + ": " + n)
  '''),
  "Geh das Wort Zeichen für Zeichen durch und zähle nur genaue Treffer.",
  ein=[["Banane", "a"], ["Banane", "n"], ["Banane", "B"]],
  req=[FOR],
  falsch=[c('''
    const wort = input("Wort: ")
    const such = input("Buchstabe: ")
    console.log(such + ": " + wort.length)
  ''')])

M("Texte", "Wort umdrehen",
  "Das Programm liest ein Wort ein und gibt es rückwärts aus. Die Zeile beginnt mit Umkehr.",
  c('''
    const wort = input("Wort: ")
    let umkehr = ""
    for (const z of wort) umkehr = z + umkehr
    console.log("Umkehr:", umkehr)
  '''),
  "Setze jedes neue Zeichen vor die Zeichen, die du schon hast.",
  ein=[["Regal"], ["Anna"], ["a"]],
  req=[FOR],
  falsch=[c('''
    const wort = input("Wort: ")
    console.log("Umkehr:", wort)
  ''')])

M("Texte", "Wörter zählen",
  "Das Programm liest eine Zeile ein. Zwischen zwei Wörtern steht genau ein Leerzeichen. Die Ausgabe nennt die Anzahl der Wörter.",
  c('''
    const text = input("Satz: ")
    const teile = text.split(" ")
    console.log("Wörter:", teile.length)
  '''),
  "An jedem Leerzeichen beginnt ein neues Wort. Die Anzahl der Stücke ist die Anzahl der Wörter.",
  ein=[["eins zwei drei"], ["Hallo"], ["a b"]],
  falsch=[c('''
    const text = input("Satz: ")
    console.log("Wörter:", text.length)
  ''')])

M("Listen", "Größte Zahl",
  "Das Programm liest eine Zeile ganzer Zahlen ein, mit Leerzeichen dazwischen, mindestens eine Zahl. Es gibt die größte aus.",
  c('''
    const teile = input("Zahlen: ").split(" ")
    let max = Number(teile[0])
    for (const t of teile) {
        const z = Number(t)
        if (z > max) max = z
    }
    console.log("Maximum:", max)
  '''),
  "Merk dir die bisher größte Zahl und vergleiche sie mit jeder weiteren.",
  ein=[["3 9 4"], ["1"], ["-5 -1"], ["8 2 8"]],
  req=[FOR],
  falsch=[c('''
    const teile = input("Zahlen: ").split(" ")
    console.log("Maximum:", teile[0])
  ''')])

M("Listen", "Summe einer Zeile",
  "Das Programm liest eine Zeile ganzer Zahlen ein, mit Leerzeichen dazwischen, und gibt ihre Summe aus.",
  c('''
    const teile = input("Zahlen: ").split(" ")
    let summe = 0
    for (const t of teile) summe = summe + Number(t)
    console.log("Summe:", summe)
  '''),
  "Jede Zahl kommt einzeln zur Summe dazu.",
  ein=[["1 2 3 4"], ["5"], ["10 20"]],
  req=[FOR],
  falsch=[c('''
    const teile = input("Zahlen: ").split(" ")
    console.log("Summe:", teile.length)
  ''')])

M("Listen", "Jedes Wort einmal",
  "Das Programm liest eine Zeile Wörter ein, mit Leerzeichen dazwischen. Jedes Wort soll nur beim ersten Vorkommen stehen bleiben, die Reihenfolge bleibt. Die Zeile beginnt mit Einmalig.",
  c('''
    const teile = input("Wörter: ").split(" ")
    const gesehen = []
    for (const w of teile) {
        if (!gesehen.includes(w)) gesehen.push(w)
    }
    console.log("Einmalig:", gesehen.join(" "))
  '''),
  "Merk dir, welche Wörter du schon ausgegeben hast, und überspringe Wiederholungen.",
  ein=[["a b a c b"], ["x"], ["n n n"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const teile = input("Wörter: ").split(" ")
    console.log("Einmalig:", teile.join(" "))
  ''')])

M("Texte", "Zifferngruppen",
  "Das Programm liest eine Ziffernfolge ein und setzt von links nach jedem dritten Zeichen ein Leerzeichen. Am Ende steht kein zusätzliches Leerzeichen. Die Zeile beginnt mit Gruppen.",
  c('''
    const ziffern = input("Ziffern: ")
    let aus = ""
    for (let i = 0; i < ziffern.length; i = i + 1) {
        if (i > 0 && i % 3 === 0) aus = aus + " "
        aus = aus + ziffern[i]
    }
    console.log("Gruppen:", aus)
  '''),
  "Zähle die Zeichen mit. Vor jedem Zeichen, dessen Platz ein Vielfaches von drei ist, kommt ein Leerzeichen, außer ganz vorn.",
  ein=[["123456"], ["1234567"], ["12"]],
  req=[FOR],
  falsch=[c('''
    input("Ziffern: ")
    console.log("Gruppen: keine")
  ''')])

M("Texte", "Ziffern verstecken",
  "Das Programm liest einen Text ein und ersetzt jede Ziffer durch einen Stern. Alle anderen Zeichen bleiben. Die Zeile beginnt mit Geheim.",
  c('''
    const text = input("Text: ")
    let aus = ""
    for (const z of text) {
        if (z >= "0" && z <= "9") aus = aus + "*"
        else aus = aus + z
    }
    console.log("Geheim:", aus)
  '''),
  "Prüfe bei jedem Zeichen, ob es zwischen 0 und 9 liegt.",
  ein=[["Zimmer 12"], ["a1b2"], ["ok"]],
  req=[FOR],
  falsch=[c('''
    const text = input("Text: ")
    console.log("Geheim:", text)
  ''')])

M("Schleifen", "Fakultät",
  "Das Programm liest eine ganze Zahl n ab 0 ein. Die Fakultät ist das Produkt aller ganzen Zahlen von 1 bis n. Für 0 und für 1 ist das Ergebnis 1.",
  c('''
    const n = Number(input("n: "))
    let f = 1
    for (let i = 2; i <= n; i = i + 1) f = f * i
    console.log("Fakultät:", f)
  '''),
  "Starte bei 1 und nimm der Reihe nach jede weitere Zahl bis n dazu.",
  ein=[["5"], ["1"], ["4"], ["0"]],
  req=[FOR, OHNE("120", "24")],
  falsch=[c('''
    const n = Number(input("n: "))
    console.log("Fakultät:", n)
  ''')])

M("Schleifen", "Primzahl",
  "Das Programm liest eine ganze Zahl ein. Ab 2 ist sie prim, wenn sie keinen Teiler außer 1 und sich selbst hat. 1 und alles darunter ist nicht prim. Die Ausgabe nennt die Zahl.",
  c('''
    const n = Number(input("Zahl: "))
    let prim = n >= 2
    for (let i = 2; i * i <= n; i = i + 1) {
        if (n % i === 0) prim = false
    }
    if (prim) console.log(n + " ist prim.")
    else console.log(n + " ist nicht prim.")
  '''),
  "Suche einen Teiler. Findest du einen, ist die Zahl nicht prim.",
  ein=[["7"], ["8"], ["2"], ["1"], ["9"]],
  req=[FOR],
  falsch=[c('''
    const n = Number(input("Zahl: "))
    console.log(n + " ist prim.")
  ''')])

M("Listen", "Gerade und ungerade",
  "Das Programm liest eine Zeile ganzer Zahlen ein, mit Leerzeichen dazwischen. Es zählt, wie viele gerade und wie viele ungerade sind. Die Null zählt als gerade.",
  c('''
    const teile = input("Zahlen: ").split(" ")
    let gerade = 0
    let ungerade = 0
    for (const t of teile) {
        if (Number(t) % 2 === 0) gerade = gerade + 1
        else ungerade = ungerade + 1
    }
    console.log("gerade " + gerade + " und ungerade " + ungerade)
  '''),
  "Der Rest beim Teilen durch zwei sagt dir, zu welcher Sorte eine Zahl gehört.",
  ein=[["1 2 3 4 5"], ["2 2 2"], ["1"], ["7 8"]],
  req=[FOR],
  falsch=[c('''
    const teile = input("Zahlen: ").split(" ")
    console.log("gerade 0 und ungerade " + teile.length)
  ''')])

M("Objekte", "Telefonbuch",
  "Im Programm stehen drei Personen: Lena ist 31, Tom ist 12 und Ida ist 18. Das Programm liest einen Namen ein. Kennt es den Namen, nennt es ihn und das Alter. Sonst kommt unbekannt.",
  c('''
    const buch = { Lena: 31, Tom: 12, Ida: 18 }
    const name = input("Name: ")
    if (buch[name] !== undefined) console.log(name + " ist " + buch[name] + ".")
    else console.log("unbekannt")
  '''),
  "Leg die drei Paare aus Name und Alter zusammen ab und suche den eingetippten Namen darin.",
  ein=[["Lena"], ["Tom"], ["Mia"], ["Ida"]],
  req=[DICT],
  falsch=[c('''
    const name = input("Name: ")
    console.log(name + " ist 0.")
  ''')])

M("Listen", "Nur die geraden",
  "Das Programm liest eine Zeile ganzer Zahlen ein, mit Leerzeichen dazwischen. Es behält nur die geraden, in derselben Reihenfolge. Gibt es keine, steht nach Gerade das Wort keine.",
  c('''
    const teile = input("Zahlen: ").split(" ")
    const gerade = teile.filter(function (t) { return Number(t) % 2 === 0 })
    if (gerade.length === 0) console.log("Gerade: keine")
    else console.log("Gerade:", gerade.join(" "))
  '''),
  "Bau eine neue Liste und nimm nur die Zahlen mit, die beim Teilen durch zwei keinen Rest lassen.",
  ein=[["1 2 3 4 5 6"], ["7 9"], ["2"], ["4 6"]],
  req=[COMPREHENSION],
  alt=[c('''
    const teile = input("Zahlen: ").split(" ")
    const gerade = []
    for (const t of teile) {
        if (Number(t) % 2 === 0) gerade.push(t)
    }
    if (gerade.length === 0) console.log("Gerade: keine")
    else console.log("Gerade:", gerade.join(" "))
  ''')],
  falsch=[c('''
    const teile = input("Zahlen: ").split(" ")
    console.log("Gerade:", teile.join(" "))
  ''')])

M("Listen", "Verdoppeln",
  "Das Programm liest eine Zeile ganzer Zahlen ein und gibt jede Zahl verdoppelt aus, in einer Zeile und in derselben Reihenfolge. Die Zeile beginnt mit Doppelt.",
  c('''
    const teile = input("Zahlen: ").split(" ")
    const doppelt = teile.map(function (t) { return String(Number(t) * 2) })
    console.log("Doppelt:", doppelt.join(" "))
  '''),
  "Aus jeder Zahl wird eine neue Zahl, doppelt so groß, und die neuen Zahlen bleiben in einer Liste.",
  ein=[["1 2 3"], ["5"], ["0 4"]],
  req=[COMPREHENSION],
  falsch=[c('''
    const teile = input("Zahlen: ").split(" ")
    console.log("Doppelt:", teile.join(" "))
  ''')])

M("Funktionen", "Begrüßung",
  "Das Programm liest einen Namen ein. Die Begrüßung lautet Hallo, dann ein Leerzeichen, dann der Name, dann ein Ausrufezeichen. Der Gruß soll aus einem eigenen Baustein kommen, der den Text zurückgibt.",
  c('''
    function gruss(name) {
        return "Hallo " + name + "!"
    }
    console.log(gruss(input("Name: ")))
  '''),
  "Der Baustein bekommt den Namen und liefert den fertigen Satz. Die Ausgabe macht der Rest des Programms.",
  ein=[["Lena"], ["Tom"], ["Ida"]],
  req=[DEF, RUECKGABE],
  alt=[c('''
    const gruss = (name) => {
        return "Hallo " + name + "!"
    }
    console.log(gruss(input("Name: ")))
  ''')],
  falsch=[c('''
    const name = input("Name: ")
    console.log("Hallo")
  ''')])

M("Funktionen", "Die kleinere Zahl",
  "Das Programm liest zwei Zahlen ein und gibt die kleinere aus. Sind beide gleich, ist diese Zahl das Ergebnis. Die Entscheidung steckt in einem eigenen Baustein, der die Zahl zurückgibt.",
  c('''
    function kleiner(a, b) {
        if (a <= b) return a
        return b
    }
    const a = Number(input("a: "))
    const b = Number(input("b: "))
    console.log("Kleiner:", kleiner(a, b))
  '''),
  "Der Baustein vergleicht seine beiden Werte und liefert einen davon zurück.",
  ein=[["3", "9"], ["4", "-1"], ["0", "0"], ["8", "2"]],
  req=[DEF, RUECKGABE],
  falsch=[c('''
    const a = Number(input("a: "))
    const b = Number(input("b: "))
    console.log("Kleiner:", a)
  ''')])

M("Fehler", "Zahl oder nicht",
  "Das Programm liest einen Text ein. Ist es eine Zahl, gibt es Zahl und den Wert aus. Sonst, und auch bei einem leeren Text, gibt es keine Zahl aus. Das Programm soll dabei nicht abstürzen.",
  c('''
    const text = input("Eingabe: ")
    try {
        const zahl = Number(text)
        if (text.trim() === "" || Number.isNaN(zahl)) throw new Error("keine Zahl")
        console.log("Zahl:", zahl)
    } catch (fehler) {
        console.log("keine Zahl")
    }
  '''),
  "Wandle den Text um und fang den Fall ab, in dem keine echte Zahl herauskommt.",
  ein=[["12"], ["abc"], ["4.5"]],
  req=[TRY],
  falsch=[c('''
    const text = input("Eingabe: ")
    console.log("Zahl:", text)
  ''')])

M("Dateien", "Notiz ablegen",
  "Das Programm liest eine Zeile ein, schreibt sie in die Datei notiz.txt und liest sie von dort wieder. Die Ausgabe beginnt mit Gelesen.",
  c('''
    const fs = require("fs")
    const text = input("Text: ")
    fs.writeFileSync("notiz.txt", text)
    const zurueck = fs.readFileSync("notiz.txt", "utf8")
    console.log("Gelesen:", zurueck)
  '''),
  "Erst in die Datei schreiben, danach genau diese Datei wieder lesen.",
  ein=[["Hallo"], ["JSLab"], ["Zeile 1"]],
  req=[IMPORT, DATEI],
  falsch=[c('''
    const text = input("Text: ")
    console.log("Gelesen: leer")
  ''')])

M("Texte", "Wörter groß beginnen",
  "Das Programm liest einen Satz aus Wörtern ein, mit einem Leerzeichen dazwischen. Jedes Wort beginnt danach mit einem Großbuchstaben, der Rest des Wortes bleibt wie er war.",
  c('''
    const teile = input("Satz: ").split(" ")
    const aus = []
    for (const w of teile) aus.push(w.slice(0, 1).toUpperCase() + w.slice(1))
    console.log(aus.join(" "))
  '''),
  "Von jedem Wort nimmst du das erste Zeichen und lässt den Rest stehen.",
  ein=[["guten tag"], ["js"], ["a b c"]],
  req=[FOR],
  falsch=[c('''
    input("Satz: ")
    console.log("klein")
  ''')])

M("Rechnen", "Alles in Sekunden",
  "Das Programm liest Stunden, Minuten und Sekunden ein, jeweils ganze Zahlen ab 0, und rechnet die Zeitspanne in Sekunden um.",
  c('''
    const stunden = Number(input("Stunden: "))
    const minuten = Number(input("Minuten: "))
    const sekunden = Number(input("Sekunden: "))
    console.log("Sekunden:", stunden * 3600 + minuten * 60 + sekunden)
  '''),
  "Eine Stunde hat sechzig Minuten, eine Minute sechzig Sekunden.",
  ein=[["1", "2", "3"], ["0", "0", "0"], ["2", "0", "1"]],
  req=[OHNE("3723", "7201")],
  falsch=[c('''
    const stunden = Number(input("Stunden: "))
    const minuten = Number(input("Minuten: "))
    const sekunden = Number(input("Sekunden: "))
    console.log("Sekunden:", stunden + minuten + sekunden)
  ''')])

M("Rechnen", "Mittelwert von drei Zahlen",
  "Das Programm liest drei Zahlen ein und gibt ihren Mittelwert mit einer Nachkommastelle aus.",
  c('''
    const a = Number(input("a: "))
    const b = Number(input("b: "))
    const d = Number(input("c: "))
    console.log("Mittel:", ((a + b + d) / 3).toFixed(1))
  '''),
  "Addiere die drei Werte und teile durch ihre Anzahl. Gerundet wird nur bei der Ausgabe.",
  ein=[["2", "4", "6"], ["1", "1", "2"], ["5", "5", "5"]],
  falsch=[c('''
    const a = Number(input("a: "))
    input("b: ")
    input("c: ")
    console.log("Mittel:", a.toFixed(1))
  ''')])

M("Entscheidungen", "Schulnote",
  "Das Programm liest eine ganze Zahl ein. 1 ist sehr gut, 2 ist gut, 3 ist befriedigend, 4 ist ausreichend, 5 ist mangelhaft und 6 ist ungenügend. Jede andere Zahl ist keine Note. Die Ausgabe beginnt mit der eingelesenen Zahl.",
  c('''
    const n = Number(input("Note: "))
    let wort = "keine Note"
    if (n === 1) wort = "sehr gut"
    else if (n === 2) wort = "gut"
    else if (n === 3) wort = "befriedigend"
    else if (n === 4) wort = "ausreichend"
    else if (n === 5) wort = "mangelhaft"
    else if (n === 6) wort = "ungenügend"
    console.log(n + ": " + wort)
  '''),
  "Sechs feste Bedeutungen, und ein letzter Fall für alles andere.",
  ein=[["1"], ["2"], ["4"], ["6"], ["9"]],
  falsch=[c('''
    const n = Number(input("Note: "))
    console.log(n + ": keine Note")
  ''')])


M("Rechnen", "Download nach Detmold",
  "Das Büro in Detmold hat nur eine schlechte DSL-Leitung mit 6 Megabit pro Sekunde. Das Programm liest die Größe einer Datei in Megabyte ein und gibt aus, wie viele Sekunden der Download dauert, auf eine Nachkommastelle gerundet. Die Ausgabe beginnt mit „Dauer:“ und endet mit „Sekunden“.",
  c('''
    const mb = Number(input("Dateigröße in MB: "))
    const sekunden = mb * 8 / 6
    console.log("Dauer:", sekunden.toFixed(1), "Sekunden")
  '''),
  "Die Leitung rechnet in Bit, die Datei in Byte. Bring beides auf dieselbe Einheit, dann teilst du.",
  ein=[["60"], ["3"], ["10"], ["100"], ["0.5"]],
  falsch=[c('''
    const mb = Number(input())
    console.log("Dauer:", (mb / 6).toFixed(1), "Sekunden")
  '''), c('''
    const mb = Number(input())
    console.log("Dauer:", (mb * 6 / 8).toFixed(1), "Sekunden")
  ''')])

# ================================================================ Schwer
S("Algorithmen", "Römische Zahlen",
  "Das Programm liest eine ganze Zahl von 1 bis 3999 ein und schreibt sie mit römischen Zeichen. Von groß nach klein gelten M 1000, D 500, C 100, L 50, X 10, V 5 und I 1. Steht ein kleineres Zeichen vor einem größeren, wird es abgezogen. So entstehen die Paare für 4, 9, 40, 90, 400 und 900. Die Zeile beginnt mit Rom.",
  c('''
    let n = Number(input("Zahl: "))
    const werte = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    const zeichen = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    let aus = ""
    for (let i = 0; i < werte.length; i = i + 1) {
        while (n >= werte[i]) {
            aus = aus + zeichen[i]
            n = n - werte[i]
        }
    }
    console.log("Rom:", aus)
  '''),
  "Nimm immer das größte Zeichen, das noch in den Rest passt, und ziehe seinen Wert ab.",
  ein=[["1"], ["4"], ["9"], ["40"], ["58"], ["1994"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const n = input("Zahl: ")
    console.log("Rom:", n)
  ''')])

S("Algorithmen", "Kartenprüfung",
  "Das Programm liest eine Ziffernfolge ein. Von rechts her wird jede zweite Ziffer verdoppelt, die rechte Ziffer selbst nicht. Wird ein Doppel größer als 9, werden 9 abgezogen. Ist die Summe aller Werte durch 10 teilbar, kommt Karte ok, sonst Karte schlecht.",
  c('''
    const ziffern = input("Nummer: ")
    let summe = 0
    let vonRechts = 0
    for (let i = ziffern.length - 1; i >= 0; i = i - 1) {
        let z = Number(ziffern[i])
        if (vonRechts % 2 === 1) {
            z = z * 2
            if (z > 9) z = z - 9
        }
        summe = summe + z
        vonRechts = vonRechts + 1
    }
    if (summe % 10 === 0) console.log("Karte ok")
    else console.log("Karte schlecht")
  '''),
  "Geh von rechts nach links. Die Verdoppplung trifft nur jede zweite Ziffer.",
  ein=[["0"], ["1"], ["18"], ["19"]],
  req=[FOR],
  falsch=[c('console.log("Karte ok")\n')])

S("Texte", "Schlüsselwort",
  "Das Programm liest einen Text aus Großbuchstaben und danach ein Schlüsselwort aus Großbuchstaben ein, beides ohne Leerzeichen. Jeder Textbuchstabe rückt um so viele Stellen vor, wie der passende Schlüsselbuchstabe vorgibt: A lässt ihn stehen, B rückt um eine Stelle, und so weiter bis Z. Der Schlüssel wiederholt sich, wenn der Text länger ist. Nach Z geht es bei A weiter. Die Zeile beginnt mit Code.",
  c('''
    const text = input("Text: ")
    const schluessel = input("Schlüssel: ")
    let aus = ""
    for (let i = 0; i < text.length; i = i + 1) {
        const k = schluessel[i % schluessel.length].charCodeAt(0) - 65
        const stelle = text[i].charCodeAt(0) - 65
        aus = aus + String.fromCharCode((stelle + k) % 26 + 65)
    }
    console.log("Code:", aus)
  '''),
  "Zum ersten Buchstaben gehört der erste Schlüsselbuchstabe, danach der nächste, und nach dem letzten wieder der erste.",
  ein=[["HALLO", "B"], ["ABC", "AAA"], ["ZOO", "B"], ["CAT", "DOG"]],
  req=[FOR],
  falsch=[c('''
    const text = input("Text: ")
    input("Schlüssel: ")
    console.log("Code:", text)
  ''')])

S("Algorithmen", "Zahlensystem",
  "Das Programm liest eine ganze Zahl ab 0 und eine Basis von 2 bis 16 ein und schreibt die Zahl in diesem Zahlensystem. Für die Werte 10 bis 15 stehen die Großbuchstaben A bis F. Die Null bleibt 0. Eine fertige Umwandlung der ganzen Zahl ist nicht erlaubt.",
  c('''
    let n = Number(input("Zahl: "))
    const basis = Number(input("Basis: "))
    const ziffern = "0123456789ABCDEF"
    if (n === 0) console.log("Darstellung: 0")
    else {
        let aus = ""
        while (n > 0) {
            aus = ziffern[n % basis] + aus
            n = Math.floor(n / basis)
        }
        console.log("Darstellung:", aus)
    }
  '''),
  "Teile die Zahl wiederholt durch die Basis und sammle die Reste von hinten nach vorn.",
  ein=[["255", "16"], ["10", "2"], ["0", "8"], ["2026", "7"]],
  req=[WHILE, R(r"(?s)\A(?!.*\btoString\s*\()", "Die Umrechnung soll Schritt für Schritt passieren.")],
  falsch=[c('''
    const n = input("Zahl: ")
    input("Basis: ")
    console.log("Darstellung:", n)
  ''')])

S("Texte", "Lauflängen",
  "Gleiche Zeichen direkt hintereinander werden zu dem Zeichen und seiner Anzahl. Aus aaabbc wird a3b2c1. Die Zeile beginnt mit Code.",
  c('''
    const text = input("Text: ")
    let aus = ""
    let i = 0
    while (i < text.length) {
        const zeichen = text[i]
        let k = 0
        while (i < text.length && text[i] === zeichen) {
            k = k + 1
            i = i + 1
        }
        aus = aus + zeichen + k
    }
    console.log("Code:", aus)
  '''),
  "Miss, wie weit ein Zeichen reicht, bevor ein anderes kommt.",
  ein=[["aaabbc"], ["abcd"], ["xx"]],
  req=[WHILE],
  falsch=[c('''
    const text = input("Text: ")
    console.log("Code:", text)
  ''')])

S("Texte", "Lauflängen lesen",
  "Ein Code wie a3b2 bedeutet drei a und danach zwei b. Zahlen sind einstellig. Die Zeile beginnt mit Text.",
  c('''
    const text = input("Code: ")
    let aus = ""
    let i = 0
    while (i < text.length) {
        const zeichen = text[i]
        i = i + 1
        const k = Number(text[i])
        i = i + 1
        let n = 0
        while (n < k) {
            aus = aus + zeichen
            n = n + 1
        }
    }
    console.log("Text:", aus)
  '''),
  "Lies abwechselnd ein Zeichen und die Anzahl, und setze das Zeichen so oft hintereinander.",
  ein=[["a3b2"], ["x1"], ["c2d2"]],
  req=[WHILE],
  falsch=[c('''
    const text = input("Code: ")
    console.log("Text:", text)
  ''')])

S("Algorithmen", "Umgekehrte polnische Notation",
  "Das Rechenzeichen steht hinter seinen beiden Zahlen. Alles ist mit Leerzeichen dazwischen. Erlaubt sind die Zeichen + - * und /. Die spätere der beiden Zahlen ist die rechte. Die Zeile beginnt mit Ergebnis.",
  c('''
    const stapel = []
    for (const teil of input("Ausdruck: ").split(" ")) {
        if (teil === "+" || teil === "-" || teil === "*" || teil === "/") {
            const rechts = stapel.pop()
            const links = stapel.pop()
            if (teil === "+") stapel.push(links + rechts)
            else if (teil === "-") stapel.push(links - rechts)
            else if (teil === "*") stapel.push(links * rechts)
            else stapel.push(links / rechts)
        } else stapel.push(Number(teil))
    }
    console.log("Ergebnis:", stapel[0])
  '''),
  "Zahlen merkst du dir der Reihe nach. Kommt ein Rechenzeichen, gelten die beiden zuletzt gemerkten Zahlen.",
  ein=[["3 4 + 2 *"], ["10 4 /"], ["2 3 4 * -"], ["8 2 /"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const text = input("Ausdruck: ")
    console.log("Ergebnis:", text)
  ''')])

S("Klassen", "Konto mit Verlauf",
  "Ein Konto startet bei 0 Euro. Befehle kommen zeilenweise. ein und ein Betrag zahlt ein, ab und ein Betrag hebt ab. Ist zu wenig Guthaben da, kommt Nicht genug Guthaben. und es wird nichts gebucht. stand zeigt den Kontostand mit zwei Nachkommastellen und dem Wort Euro. ende beendet die Befehle. Danach stehen die erfolgreichen Buchungen nummeriert, Einnahmen mit Plus und Ausgaben mit Minus.",
  c('''
    class Konto {
        constructor() {
            this.stand = 0
            this.verlauf = []
        }
        einzahlen(betrag) {
            this.stand = this.stand + betrag
            this.verlauf.push(betrag)
        }
        abheben(betrag) {
            if (betrag > this.stand) console.log("Nicht genug Guthaben.")
            else {
                this.stand = this.stand - betrag
                this.verlauf.push(-betrag)
            }
        }
    }
    const konto = new Konto()
    while (true) {
        const teile = input("Befehl: ").split(" ")
        if (teile[0] === "ende") break
        if (teile[0] === "stand") console.log("Kontostand: " + konto.stand.toFixed(2) + " Euro")
        else if (teile[0] === "ein") konto.einzahlen(Number(teile[1]))
        else if (teile[0] === "ab") konto.abheben(Number(teile[1]))
    }
    for (let i = 0; i < konto.verlauf.length; i = i + 1) {
        const b = konto.verlauf[i]
        const vorzeichen = b >= 0 ? "+" : "-"
        console.log((i + 1) + ". " + vorzeichen + Math.abs(b).toFixed(2))
    }
  '''),
  "Das Konto merkt sich Stand und Buchungen selbst. Abgelehnte Abhebungen landen nicht im Verlauf.",
  ein=[["ein 50", "ab 20", "ab 100", "stand", "ein 12.5", "ende"], ["stand", "ab 1", "ende"], ["ein 10", "ab 10", "stand", "ende"]],
  req=[KLASSE, WHILE],
  falsch=[c('''
    while (true) {
        const zeile = input("Befehl: ")
        if (zeile === "ende") break
        console.log("Kontostand: 0.00 Euro")
    }
  ''')])

S("Listen", "Längste Steigung",
  "Das Programm liest eine Zeile ganzer Zahlen ein, mindestens eine. Gesucht ist die längste Folge direkt benachbarter Zahlen, in der jede Zahl größer ist als die davor. Bei gleicher Länge gewinnt die erste Folge. Zuerst kommt die Länge, darunter die Zahlen mit Leerzeichen dazwischen.",
  c('''
    const zahlen = input("Zahlen: ").split(" ").map(function (t) { return Number(t) })
    let beste = [zahlen[0]]
    let aktuell = [zahlen[0]]
    for (let i = 1; i < zahlen.length; i = i + 1) {
        if (zahlen[i] > aktuell[aktuell.length - 1]) aktuell.push(zahlen[i])
        else aktuell = [zahlen[i]]
        if (aktuell.length > beste.length) beste = aktuell.slice()
    }
    console.log("Länge:", beste.length)
    console.log(beste.join(" "))
  '''),
  "Merk dir die laufende Folge und die bisher beste. Eine kleinere oder gleiche Zahl fängt eine neue Folge an.",
  ein=[["5 1 2 3 2 4 6 8 1"], ["9 7 5"], ["1 2 1 2"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const zahlen = input("Zahlen: ").split(" ")
    console.log("Länge:", zahlen.length)
    console.log(zahlen.join(" "))
  ''')])

S("Algorithmen", "Klammern prüfen",
  "Das Programm liest einen Text ein. Öffnende und schließende runde Bögen müssen paarweise stimmen und richtig ineinander liegen. Fehlt eine Schließung, kommt offen. Kommt eine Schließung zu früh, kommt zu. Sonst stimmig. Andere Zeichen zählen nicht.",
  c('''
    const text = input("Text: ")
    const stapel = []
    let art = "stimmig"
    for (const z of text) {
        if (z === "(") stapel.push(z)
        else if (z === ")") {
            if (stapel.length === 0) art = "zu"
            else stapel.pop()
        }
    }
    if (art === "stimmig" && stapel.length > 0) art = "offen"
    console.log(art)
  '''),
  "Merk dir jede Öffnung. Bei einer Schließung nimm die letzte Öffnung zurück. Geht das nicht, war sie zu früh.",
  ein=[["(())"], ["(()"], [")("], ["a(b)c"]],
  req=[FOR, LISTE],
  falsch=[c('''
    input("Text: ")
    console.log("stimmig")
  ''')])

S("Listen", "Zwei sortierte Zeilen mischen",
  "Das Programm liest zwei Zeilen mit aufsteigend sortierten ganzen Zahlen ein, mit Leerzeichen dazwischen. Es mischt sie zu einer einzigen aufsteigenden Zeile. Die Zeile beginnt mit Mischung.",
  c('''
    function zahlen(zeile) {
        return zeile.split(" ").map(function (t) { return Number(t) })
    }
    const a = zahlen(input("Erste: "))
    const b = zahlen(input("Zweite: "))
    const aus = []
    let i = 0
    let j = 0
    while (i < a.length && j < b.length) {
        if (a[i] <= b[j]) {
            aus.push(a[i])
            i = i + 1
        } else {
            aus.push(b[j])
            j = j + 1
        }
    }
    while (i < a.length) {
        aus.push(a[i])
        i = i + 1
    }
    while (j < b.length) {
        aus.push(b[j])
        j = j + 1
    }
    console.log("Mischung:", aus.join(" "))
  '''),
  "Geh beide Zeilen von vorn durch und nimm immer die kleinere der beiden aktuellen Zahlen.",
  ein=[["1 3 5", "2 4 6"], ["1", "2"], ["5 9", "1"]],
  req=[WHILE],
  falsch=[c('''
    const a = input("Erste: ")
    const b = input("Zweite: ")
    console.log("Mischung:", a + " " + b)
  ''')])

S("Texte", "Anagramm",
  "Das Programm liest zwei Wörter ein. Sie sind ein Anagramm, wenn sie dieselben Buchstaben gleich oft enthalten. Groß und klein zählen gleich. Die Ausgabe ist ja Anagramm oder nein.",
  c('''
    function normal(s) {
        const zeichen = []
        for (const z of s.toLowerCase()) zeichen.push(z)
        zeichen.sort()
        return zeichen.join("")
    }
    const a = input("Erstes: ")
    const b = input("Zweites: ")
    if (normal(a) === normal(b)) console.log("ja Anagramm")
    else console.log("nein")
  '''),
  "Bring beide Wörter in dieselbe Buchstabenreihenfolge und vergleiche sie dann.",
  ein=[["listen", "silent"], ["hallo", "hola"], ["Anna", "anna"]],
  req=[FOR, RUECKGABE],
  falsch=[c('''
    const a = input("Erstes: ")
    const b = input("Zweites: ")
    if (a === b) console.log("ja Anagramm")
    else console.log("nein")
  ''')])

S("Texte", "Zahlen aus der Zeile",
  "In der Zeile wechseln Name und ganze Zahl, mit einem Strichpunkt dazwischen. Das Programm summiert nur die Zahlen. Die Zeile beginnt mit Summe.",
  c('''
    const teile = input("Zeile: ").split(";")
    let summe = 0
    for (let i = 1; i < teile.length; i = i + 2) summe = summe + Number(teile[i])
    console.log("Summe:", summe)
  '''),
  "Nach jedem Namen kommt eine Zahl. Nimm nur diese Stellen.",
  ein=[["Lena;2;Tom;3"], ["Ida;10"], ["A;1;B;1;C;1"]],
  req=[FOR],
  falsch=[c('''
    const teile = input("Zeile: ").split(";")
    console.log("Summe:", teile.length)
  ''')])

S("Klassen", "Rechteck und Quadrat",
  "Ein Quadrat ist ein besonderes Rechteck mit zwei gleichen Seiten. Das Programm liest eine Zeile. Sie beginnt mit rechteck und dann Breite und Höhe, oder mit quadrat und dann der Seitenlänge. Ausgegeben wird die Fläche. Breite mal Höhe, beim Quadrat Seite mal Seite.",
  c('''
    class Rechteck {
        constructor(b, h) {
            this.b = b
            this.h = h
        }
        flaeche() {
            return this.b * this.h
        }
    }
    class Quadrat extends Rechteck {
        constructor(seite) {
            super(seite, seite)
        }
    }
    const teile = input("Form: ").split(" ")
    let form
    if (teile[0] === "quadrat") form = new Quadrat(Number(teile[1]))
    else form = new Rechteck(Number(teile[1]), Number(teile[2]))
    console.log("Fläche:", form.flaeche())
  '''),
  "Das Quadrat braucht keine eigene Flächenrechnung, wenn es ein Rechteck mit gleichen Seiten ist.",
  ein=[["rechteck 3 4"], ["quadrat 5"], ["rechteck 1 8"]],
  req=[KLASSE, VERERBUNG, RUECKGABE, OHNE("12", "25")],
  alt=[c('''
    class Rechteck {
        constructor(b, h) {
            this.b = b
            this.h = h
        }
        flaeche() {
            return this.h * this.b
        }
    }
    class Quadrat extends Rechteck {
        constructor(seite) {
            super(seite, seite)
        }
    }
    const teile = input("Form: ").split(" ")
    const form = teile[0] === "quadrat"
        ? new Quadrat(Number(teile[1]))
        : new Rechteck(Number(teile[1]), Number(teile[2]))
    console.log("Fläche:", form.flaeche())
  ''')],
  falsch=[c('''
    const teile = input("Form: ").split(" ")
    console.log("Fläche:", teile[1])
  ''')])

S("Dateien", "Zeilen sammeln",
  "Zeilen kommen nacheinander, bis eine Zeile nur aus ende besteht. Die vorherigen Zeilen werden in die Datei liste.txt geschrieben und von dort wieder gelesen. Die Ausgabe nennt die Anzahl der gelesenen Zeilen. ende selbst zählt nicht. Kommt sofort ende, ist die Anzahl 0.",
  c('''
    const fs = require("fs")
    const zeilen = []
    while (true) {
        const zeile = input("Zeile: ")
        if (zeile === "ende") break
        zeilen.push(zeile)
    }
    fs.writeFileSync("liste.txt", zeilen.join("\\n"))
    const zurueck = fs.readFileSync("liste.txt", "utf8")
    const anzahl = zurueck.trim() === "" ? 0 : zurueck.split("\\n").length
    console.log("Zeilen:", anzahl)
  '''),
  "Sammle zuerst, schreibe die Sammlung in einem Rutsch, und zähle danach das, was wieder aus der Datei kommt.",
  ein=[["a", "b", "ende"], ["ende"], ["nur", "ende"]],
  req=[WHILE, IMPORT, DATEI],
  falsch=[c('''
    while (true) {
        const zeile = input("Zeile: ")
        if (zeile === "ende") break
    }
    console.log("Zeilen: 9")
  ''')])

S("Objekte", "Häufigstes Wort",
  "Das Programm liest eine Zeile Wörter ein, mit Leerzeichen dazwischen. Es nennt das Wort, das am häufigsten vorkommt, und wie oft. Bei Gleichstand gewinnt das Wort, das zuerst steht. Die Zeile beginnt mit Spitze.",
  c('''
    const teile = input("Wörter: ").split(" ")
    const zaehlung = {}
    for (const w of teile) {
        if (zaehlung[w] === undefined) zaehlung[w] = 0
        zaehlung[w] = zaehlung[w] + 1
    }
    let bestes = teile[0]
    for (const w of teile) {
        if (zaehlung[w] > zaehlung[bestes]) bestes = w
    }
    console.log("Spitze:", bestes, zaehlung[bestes])
  '''),
  "Zähle jedes Wort mit. Danach gewinnt das Wort mit der größten Zahl, bei Gleichstand das frühere.",
  ein=[["der der die"], ["a b a b"], ["x"]],
  req=[FOR, DICT],
  falsch=[c('''
    const teile = input("Wörter: ").split(" ")
    console.log("Spitze:", teile[0], 0)
  ''')])

S("Algorithmen", "Primzahlen unter einer Grenze",
  "Das Programm liest eine Grenze n ein und findet alle Primzahlen, die echt kleiner als n sind. Zuerst kommt die Anzahl. Darunter stehen die Primzahlen mit Leerzeichen dazwischen, oder das Wort keine, wenn es keine gibt.",
  c('''
    const n = Number(input("Grenze: "))
    const liste = []
    for (let k = 2; k < n; k = k + 1) {
        let prim = true
        for (let i = 2; i * i <= k; i = i + 1) {
            if (k % i === 0) prim = false
        }
        if (prim) liste.push(k)
    }
    console.log("Anzahl:", liste.length)
    if (liste.length === 0) console.log("keine")
    else console.log(liste.join(" "))
  '''),
  "Prüfe jede Zahl unter der Grenze. Eine Zahl ist prim, wenn kein kleinerer Teiler außer 1 sie teilt.",
  ein=[["10"], ["2"], ["3"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const n = Number(input("Grenze: "))
    console.log("Anzahl:", n)
    console.log("keine")
  ''')])

S("Rechnen", "Zinsen über Jahre",
  "Das Programm liest ein Startkapital in ganzen Euro, einen Prozentsatz als ganze Zahl und eine Anzahl Jahre ein. Jedes Jahr wächst das Kapital um diesen Prozentsatz. Gerechnet wird Jahr für Jahr, ohne extra zu runden. Die Zeile beginnt mit Kapital.",
  c('''
    let kapital = Number(input("Start: "))
    const prozent = Number(input("Prozent: "))
    const jahre = Number(input("Jahre: "))
    for (let i = 0; i < jahre; i = i + 1) kapital = kapital * (100 + prozent) / 100
    console.log("Kapital:", kapital)
  '''),
  "In jedem Jahr kommt der Prozentsatz des aktuellen Kapitals dazu. Das neue Kapital ist die Grundlage für das nächste Jahr.",
  ein=[["100", "10", "2"], ["100", "0", "5"], ["200", "50", "1"]],
  req=[FOR, OHNE("121", "300")],
  falsch=[c('''
    const kapital = Number(input("Start: "))
    input("Prozent: ")
    input("Jahre: ")
    console.log("Kapital:", kapital)
  ''')])

S("Algorithmen", "Selbst sortieren",
  "Das Programm liest eine Zeile ganzer Zahlen ein und gibt sie aufsteigend aus, mit Leerzeichen dazwischen. Eine fertige Sortierhilfe ist nicht erlaubt. Die Zeile beginnt mit Sortiert.",
  c('''
    const zahlen = input("Zahlen: ").split(" ").map(function (t) { return Number(t) })
    for (let i = 0; i < zahlen.length; i = i + 1) {
        for (let j = 0; j < zahlen.length - 1; j = j + 1) {
            if (zahlen[j] > zahlen[j + 1]) {
                const tmp = zahlen[j]
                zahlen[j] = zahlen[j + 1]
                zahlen[j + 1] = tmp
            }
        }
    }
    console.log("Sortiert:", zahlen.join(" "))
  '''),
  "Geh die Nachbarn wiederholt durch und tausche, wenn der linke größer ist als der rechte.",
  ein=[["3 1 2"], ["5"], ["2 1"]],
  req=[FOR, R(r"(?s)\A(?!.*\.sort\s*\()", "Ordne die Zahlen selbst, ohne eine fertige Sortierhilfe."), OHNE("1 2 3")],
  falsch=[c('''
    const zahlen = input("Zahlen: ")
    console.log("Sortiert:", zahlen)
  ''')])

S("Rechnen", "Tag im Jahr",
  "Kein Schaltjahr. Das Programm liest Tag und Monat ein. Die Monate haben der Reihe nach 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30 und 31 Tage. Ausgegeben wird, der wievielte Tag im Jahr das Datum ist.",
  c('''
    const tag = Number(input("Tag: "))
    const monat = Number(input("Monat: "))
    const laengen = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    let summe = tag
    for (let m = 0; m < monat - 1; m = m + 1) summe = summe + laengen[m]
    console.log("Tag:", summe)
  '''),
  "Addiere die vollen Monate vor dem genannten Monat und lege den Tag obendrauf.",
  ein=[["1", "1"], ["31", "12"], ["1", "3"]],
  req=[FOR, LISTE],
  falsch=[c('''
    const tag = Number(input("Tag: "))
    input("Monat: ")
    console.log("Tag:", tag)
  ''')])

S("Texte", "Morse",
  "Nur diese Buchstaben kommen vor: A .-, E ., H ...., I .., O ---, S ... . Zwischen den Zeichen eines Buchstabens steht nichts, zwischen Buchstaben ein Leerzeichen. Die Zeile beginnt mit Morse.",
  c('''
    const code = { A: ".-", E: ".", H: "....", I: "..", O: "---", S: "..." }
    const text = input("Text: ")
    const teile = []
    for (const z of text) teile.push(code[z])
    console.log("Morse:", teile.join(" "))
  '''),
  "Übersetze jeden Buchstaben für sich und setze die Ergebnisse mit einem Leerzeichen zusammen.",
  ein=[["SOS"], ["E"], ["A"], ["HI"]],
  req=[FOR, DICT],
  falsch=[c('''
    const text = input("Text: ")
    console.log("Morse:", text)
  ''')])

S("Texte", "Buchstaben zählen",
  "Das Programm liest ein Wort aus Kleinbuchstaben ein und zählt jeden Buchstaben. Je eine Zeile, alphabetisch sortiert: der Buchstabe und seine Anzahl.",
  c('''
    const text = input("Wort: ")
    const zaehlung = {}
    for (const z of text) {
        if (zaehlung[z] === undefined) zaehlung[z] = 0
        zaehlung[z] = zaehlung[z] + 1
    }
    const buchstaben = Object.keys(zaehlung).sort()
    for (const b of buchstaben) console.log(b + " " + zaehlung[b])
  '''),
  "Zähle zuerst, dann geh die vorkommenden Buchstaben von A nach Z durch.",
  ein=[["abba"], ["ccc"], ["z"]],
  req=[FOR, DICT],
  falsch=[c('''
    const text = input("Wort: ")
    console.log(text + " 1")
  ''')])

S("Algorithmen", "Größter gemeinsamer Teiler",
  "Das Programm liest zwei ganze Zahlen ein, die zweite ist nicht 0, und gibt ihren größten gemeinsamen Teiler aus. Die Zeile beginnt mit GGT.",
  c('''
    let a = Number(input("a: "))
    let b = Number(input("b: "))
    while (b !== 0) {
        const rest = a % b
        a = b
        b = rest
    }
    console.log("GGT:", a)
  '''),
  "Ersetze die größere Zahl durch den Rest der Division, bis ein Rest 0 ist. Die andere Zahl ist dann der Teiler.",
  ein=[["48", "18"], ["7", "1"], ["10", "15"]],
  req=[WHILE],
  alt=[c('''
    let a = Number(input("a: "))
    let b = Number(input("b: "))
    while (a !== b) {
        if (a > b) a = a - b
        else b = b - a
    }
    console.log("GGT:", a)
  ''')],
  falsch=[c('''
    const a = Number(input("a: "))
    const b = Number(input("b: "))
    console.log("GGT:", a + b)
  ''')])

S("Schleifen", "Höchster Wert unterwegs",
  "Das Programm liest eine Startzahl ab 1 ein. Solange die Zahl nicht 1 ist, wird eine gerade Zahl halbiert und eine ungerade Zahl verdreifacht und um eins erhöht. Ausgegeben wird die größte Zahl, die dabei vorkommt, den Start eingeschlossen. Die Zeile beginnt mit Hoch.",
  c('''
    let n = Number(input("Start: "))
    let hoch = n
    while (n !== 1) {
        if (n % 2 === 0) n = n / 2
        else n = n * 3 + 1
        if (n > hoch) hoch = n
    }
    console.log("Hoch:", hoch)
  '''),
  "Merk dir neben der aktuellen Zahl auch die größte, die du bisher gesehen hast.",
  ein=[["6"], ["1"], ["7"]],
  req=[WHILE],
  falsch=[c('''
    const n = Number(input("Start: "))
    console.log("Hoch:", n)
  ''')])

S("Mengen", "Gemeinsame Einträge",
  "Das Programm liest zwei Zeilen ein, Einträge mit Leerzeichen dazwischen. Ausgegeben werden die Einträge, die in beiden Zeilen vorkommen, jeder nur einmal, in der Reihenfolge der ersten Zeile. Gibt es keine, steht nach Gemeinsam das Wort keine.",
  c('''
    const links = input("Links: ").split(" ")
    const rechts = new Set(input("Rechts: ").split(" "))
    const aus = []
    const gesehen = new Set()
    for (const z of links) {
        if (rechts.has(z) && !gesehen.has(z)) {
            aus.push(z)
            gesehen.add(z)
        }
    }
    if (aus.length === 0) console.log("Gemeinsam: keine")
    else console.log("Gemeinsam:", aus.join(" "))
  '''),
  "Leg die zweite Zeile so ab, dass du schnell prüfen kannst, ob ein Eintrag darin vorkommt. Doppelte aus der ersten Zeile überspringst du.",
  ein=[["1 2 3 4", "3 5 4"], ["1", "2"], ["5 5 1", "1 1 5"]],
  req=[FOR, MENGE],
  falsch=[c('''
    const links = input("Links: ")
    input("Rechts: ")
    console.log("Gemeinsam:", links)
  ''')])


LEVELS = [
    {"id": "leicht", "title": "Leicht", "description": "Kurze Aufgaben zum Aufwärmen: Ausgaben, Rechnen, Eingaben und erste Entscheidungen.", "exercises": LEICHT},
    {"id": "mittel", "title": "Mittel", "description": "Schleifen, Arrays, Texte und Objekte. Hier musst du schon etwas tüfteln.", "exercises": MITTEL},
    {"id": "schwer", "title": "Schwer", "description": "Klassische Knobelaufgaben: Verschlüsselung, Prüfziffern, Algorithmen und Klassen.", "exercises": SCHWER},
]
