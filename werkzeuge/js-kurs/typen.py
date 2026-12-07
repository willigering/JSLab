# Lektion l28 – Typen umwandeln (steht im Lernpfad nach l10, ID bleibt fest).
from baukasten import A, Q, R, IF, WHILE, c, lektion, begriff

LESSONS = []
GLOSSARY = []

PRUEFUNG = R(r"isNaN|isInteger|isFinite|\.test\s*\(|\.match\s*\(", "Prüfe nach der Umwandlung, ob wirklich eine brauchbare Zahl entstanden ist.")

LESSONS.append(lektion(
    "l28", "Typen umwandeln & Eingaben absichern", 2,
    "Aus Text wird eine Zahl, aus einer Zahl wieder Text. Und wenn jemand Unsinn eintippt, rechnet dein Programm trotzdem nicht mit Müll weiter.",
    "",
    'for (const text of ["42", "2,5", "viele"]) {\n    const zahl = Number(text.replace(",", "."))\n    if (Number.isNaN(zahl)) {\n        console.log(text, "ist keine Zahl")\n    } else {\n        console.log(text, "ergibt", zahl)\n    }\n}\n',
    "Probier absichtlich falsche und leere Eingaben aus. Nur so siehst du, ob dein Programm sie wirklich abfängt.",
    [
        Q("Was liefert Math.trunc(-2.7)?", ["-3", "-2", "2", "NaN"], 1, "trunc schneidet die Nachkommastellen ab, also in Richtung null."),
        Q('Welchen Wert hat Boolean("false")?', ["true", "false", "NaN", "undefined"], 0, "Jeder nicht leere Text ist wahr, egal was darin steht."),
        Q('Was liefert Number("12px")?', ["12", "0", "NaN", "einen Fehler"], 2, "Number verlangt, dass der ganze Text eine Zahl ist. parseInt würde 12 liefern."),
    ],
    [
        A("Komma erlaubt", "Das Programm liest einen Preis ein, der mit Komma oder Punkt geschrieben sein darf, und gibt den Preis für drei Stück mit zwei Nachkommastellen aus. Die Ausgabe beginnt mit „Drei Stück: “.",
          'const preis = Number(input("Preis: ").replace(",", "."))\nconsole.log(`Drei Stück: ${(3 * preis).toFixed(2)}`)\n',
          "Die Umwandlung kennt nur den Punkt. Bring den Text vorher in die passende Form.", ein=[["2,5"], ["1.20"], ["4"]],
          alt=['const t = input().replace(",", ".")\nconsole.log("Drei Stück:", (parseFloat(t) * 3).toFixed(2))\n'],
          falsch=['console.log("Drei Stück: " + (3 * parseInt(input(), 10)).toFixed(2))\n']),
        A("Abschneiden oder runden", "Das Programm liest eine Kommazahl (mit Punkt) ein und gibt in der ersten Zeile den Teil vor dem Punkt aus („Abgeschnitten: …“) und in der zweiten die gerundete ganze Zahl („Gerundet: …“).",
          'const x = Number(input("Zahl: "))\nconsole.log("Abgeschnitten:", Math.trunc(x))\nconsole.log("Gerundet:", Math.round(x))\n',
          "Es gibt zwei verschiedene Wege zur ganzen Zahl. In der Theorie stehen sie nebeneinander.", ein=[["3.9"], ["-3.9"], ["7.2"]],
          alt=['const t = input()\nconsole.log("Abgeschnitten:", parseInt(t, 10))\nconsole.log("Gerundet:", Math.round(Number(t)))\n'],
          falsch=['const x = Number(input())\nconsole.log("Abgeschnitten:", Math.floor(x))\nconsole.log("Gerundet:", Math.round(x))\n']),
        A("Zahl oder nicht", "Das Programm liest eine Eingabe. Ist sie eine ganze Zahl, gibt es ihr Dreifaches aus („Dreifach: …“), sonst „Keine ganze Zahl: …“ mit der Eingabe.",
          'const text = input("Wert: ")\nconst zahl = Number(text)\nif (Number.isInteger(zahl)) {\n    console.log("Dreifach:", zahl * 3)\n} else {\n    console.log("Keine ganze Zahl:", text)\n}\n',
          "Wandle erst um und frag danach, ob das Ergebnis eine ganze Zahl ist.", ein=[["14"], ["-2"], ["2.5"], ["elf"], ["12px"]], req=[PRUEFUNG],
          falsch=['const t = input()\nconst z = parseInt(t, 10)\nif (Number.isNaN(z)) {\n    console.log("Keine ganze Zahl:", t)\n} else {\n    console.log("Dreifach:", z * 3)\n}\n']),
        A("Hartnäckig fragen", "Das Programm fragt so lange, bis eine ganze Zahl größer als 0 eingegeben wird. Jede andere Eingabe beantwortet es mit „Bitte eine positive ganze Zahl.“. Am Ende gibt es „Anzahl: …“ aus.",
          'let n\nwhile (true) {\n    n = Number(input("Anzahl: "))\n    if (Number.isInteger(n) && n > 0) break\n    console.log("Bitte eine positive ganze Zahl.")\n}\nconsole.log("Anzahl:", n)\n',
          "Zwei Dinge können nicht stimmen: Die Eingabe ist keine ganze Zahl, oder sie ist zu klein.", ein=[["x", "0", "4"], ["7"], ["-1", "2.5", "9"]], req=[WHILE, PRUEFUNG]),
        A("Summe trotz Störungen", "Das Programm liest Zeilen, bis „fertig“ kommt. Alle Zahlen werden addiert, andere Zeilen mit „Übersprungen: …“ gemeldet. Leere Zeilen zählen ebenfalls als übersprungen. Am Ende erscheint „Summe: …“.",
          'let summe = 0\nwhile (true) {\n    const text = input()\n    if (text === "fertig") break\n    const zahl = Number(text)\n    if (text.trim() === "" || Number.isNaN(zahl)) {\n        console.log("Übersprungen:", text)\n    } else {\n        summe += zahl\n    }\n}\nconsole.log("Summe:", summe)\n',
          "Prüfe zuerst auf das Schlusswort. Denk daran, dass ein leerer Text bei der Umwandlung zu 0 wird.", ein=[["3", "x", "4", "fertig"], ["fertig"], ["10", "", "-2", "zwei", "fertig"]], req=[PRUEFUNG],
          falsch=['let s = 0\nwhile (true) {\n    const t = input()\n    if (t === "fertig") break\n    const z = Number(t)\n    if (Number.isNaN(z)) console.log("Übersprungen:", t)\n    else s += z\n}\nconsole.log("Summe:", s)\n']),
        A("Binär lesen", "Das Programm liest eine Binärzahl ein und gibt den Wert im Zehnersystem aus („Dezimal: …“). Enthält die Eingabe andere Zeichen als 0 und 1, erscheint „Keine Binärzahl.“.",
          'const text = input("Binär: ")\nlet gueltig = text.length > 0\nfor (const z of text) {\n    if (z !== "0" && z !== "1") gueltig = false\n}\nif (gueltig) {\n    console.log("Dezimal:", parseInt(text, 2))\n} else {\n    console.log("Keine Binärzahl.")\n}\n',
          "Die Umwandlung bricht beim ersten fremden Zeichen nur ab und meldet nichts. Prüfe deshalb vorher jedes Zeichen.", ein=[["1010"], ["11111111"], ["102"], ["abc"]],
          alt=['const t = input()\nconsole.log(/^[01]+$/.test(t) ? "Dezimal: " + parseInt(t, 2) : "Keine Binärzahl.")\n'],
          falsch=['const w = parseInt(input(), 2)\nconsole.log(Number.isNaN(w) ? "Keine Binärzahl." : "Dezimal: " + w)\n']),
        A("Antwort verstehen", "Das Programm liest eine Antwort ein. „ja“ und „j“ in beliebiger Schreibweise und mit Leerzeichen am Rand ergeben „Zugestimmt: true“, alles andere „Zugestimmt: false“.",
          'const antwort = input("Einverstanden? ").trim().toLowerCase()\nconsole.log("Zugestimmt:", antwort === "ja" || antwort === "j")\n',
          "Bring den Text zuerst in eine einheitliche Form. Ein Vergleich liefert schon den Wahrheitswert.", ein=[["  JA "], ["j"], ["nein"], ["false"]],
          alt=['const a = input().trim().toLowerCase()\nif (["ja", "j"].includes(a)) {\n    console.log("Zugestimmt: true")\n} else {\n    console.log("Zugestimmt: false")\n}\n'],
          falsch=['console.log("Zugestimmt:", Boolean(input()))\n']),
        A("Quersumme", "Das Programm liest eine ganze Zahl ab 0 ein und gibt die Summe ihrer Ziffern aus („Quersumme: …“).",
          'const text = input("Zahl: ")\nlet summe = 0\nfor (const ziffer of text) {\n    summe += Number(ziffer)\n}\nconsole.log("Quersumme:", summe)\n',
          "Als Text lässt sich eine Zahl Zeichen für Zeichen durchgehen.", ein=[["4721"], ["0"], ["999999"]],
          alt=['let z = Number(input())\nlet s = 0\nwhile (z > 0) {\n    s += z % 10\n    z = Math.floor(z / 10)\n}\nconsole.log("Quersumme:", s)\n'],
          falsch=['let s = ""\nfor (const z of input()) s += z\nconsole.log("Quersumme:", s)\n']),
    ]))

GLOSSARY += [
    begriff("Umwandlung", "Aus einem Wert entsteht ein neuer Wert eines anderen Typs. Das Original bleibt.", 'Number("42")'),
]
