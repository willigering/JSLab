# JSLab – Bausteine für den Kursgenerator (Lektionen und freie Aufgaben).
# Die erwartete Ausgabe jeder Aufgabe wird NICHT von Hand getippt, sondern von kurs.py durch echtes Ausführen der
# Musterlösung mit den Test-Eingaben erzeugt. So können Aufgabentext, Beispiel und Prüfung nie auseinanderlaufen.
import re
import textwrap

STARTCODE = "// Schreib hier deinen Code\n"


def c(code):
    """Codeblock aus einem eingerückten Python-String (führende Leerzeile und gemeinsame Einrückung weg)."""
    return textwrap.dedent(code).strip("\n") + "\n"


def block(text):
    return "```ausgabe\n" + text.strip("\n") + "\n```"


def Q(frage, optionen, richtig, erklaerung):
    return {"question": frage, "options": list(optionen), "correct": richtig, "explanation": erklaerung}


def R(muster, meldung, roh=False):
    r = {"pattern": muster, "message": meldung}
    if roh:
        r["raw"] = True
    return r


def OHNE(*werte, meldung="Lass das Programm diese Werte selbst ausrechnen, statt sie einzutippen."):
    """Anforderung: keiner der Werte steht wörtlich im Code (sonst wurde das Ergebnis nur abgetippt)."""
    alts = "|".join(re.escape(w).replace("\\ ", " ") for w in werte)
    return R(r"(?s)\A(?!.*(?<![\w.])(?:" + alts + r")(?!\w|\.\d))", meldung)


def NUR_EINMAL(wort, meldung):
    """Anforderung: das Wort steht genau einmal im Code."""
    w = re.escape(wort)
    return R(r"(?s)\A(?!.*" + w + r".*" + w + r").*" + w, meldung)


# Weiche Anforderungen: Stimmt die Ausgabe, zählt die Aufgabe trotzdem – es gibt nur einen freundlichen Hinweis.
# Wer nur die Ausgabe abtippt, besteht nicht.
WHILE = R(r"\bwhile\b", "Lass die Schleife aus dieser Lektion die Wiederholung übernehmen.")
FOR = R(r"\bfor\b", "Lass eine Schleife die Wiederholung übernehmen, statt jede Zeile einzeln zu schreiben.")
LISTE = R(r"\[|\.split\s*\(", "Leg die Werte zusammen in einem Array ab.")
DICT = R(r"\{", "Leg die Paare in einem Objekt ab.")
MENGE = R(r"\bnew\s+Set\b", "Leg die Werte in einer Menge ab.")
DEF = R(r"\bfunction\b|=>", "Pack den Teil, der sich wiederholt, in eine eigene Funktion.")
RUECKGABE = R(r"\breturn\b", "Lass deine Funktion das Ergebnis zurückgeben, statt es selbst auszugeben.")
KLASSE = R(r"\bclass\s+\w+", "Bau dir für die Dinge in der Aufgabe eine eigene Klasse.")
VERERBUNG = R(r"\bextends\b", "Lass die speziellen Klassen von einer gemeinsamen Klasse erben.")
IMPORT = R(r"\brequire\s*\(", "Hol dir die passende Hilfe aus einem Modul.")
DATEI = R(r"readFileSync|writeFileSync", "Lass das Programm wirklich mit einer Datei arbeiten.")
TRY = R(r"\btry\b", "Fang den Fehler ab, statt das Programm abstürzen zu lassen.")
COMPREHENSION = R(r"\.(map|filter)\s*\(", "Bau die neue Liste mit map oder filter.")
IF = R(r"\bif\b", "Lass das Programm selbst entscheiden, statt das Ergebnis fest einzutippen.")


def A(titel, text, loesung, tipp, ein=None, req=None, anzeige="auto", alt=(), falsch=(), vergleich=None, thema=""):
    """Eine Aufgabe.
    ein:     None (keine Eingabe) oder Liste von Testfällen, jeder Testfall ist eine Liste von Eingabezeilen.
    anzeige: "auto" = Beispiel aus der echten Ausgabe erzeugen, None = kein Beispiel anhängen, Text = eigener Block.
    alt:     andere, ebenfalls richtige Lösungen (Test der Toleranz der Prüfung).
    falsch:  typische falsche Lösungen (dürfen die Prüfung nicht bestehen)."""
    return {
        "title": titel, "task": text, "solution": loesung, "hint": tipp,
        "_ein": ein, "_anzeige": anzeige, "_vergleich": vergleich,
        "requirements": list(req or []), "alternatives": list(alt), "wrong": list(falsch), "topic": thema,
    }


def lektion(id, titel, stufe, intro, erklaerung, beispiel, hinweis, quiz, aufgaben, beispiel_eingabe=()):
    for i, a in enumerate(aufgaben, 1):
        a["id"] = f"{id}a{i}"
    return {
        "id": id, "title": titel, "stage": stufe, "intro": intro, "explanation": erklaerung.strip("\n"),
        "example": beispiel, "exampleInput": list(beispiel_eingabe), "note": hinweis, "quiz": quiz, "exercises": aufgaben,
    }


def begriff(wort, erklaerung, beispiel=""):
    return {"term": wort, "explanation": erklaerung, "example": beispiel}
