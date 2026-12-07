# Ausführliche Lektionstexte aus erklaerungen/*.md.
# Aufbau je Lektion:  "=== l01", optional "titel:", "intro:", "note:", dann "---" und der Text.
# ```js-run   vollständiges Programm; optional direkt danach ```eingabe. Die Ausgabe wird durch echtes Ausführen erzeugt.
# ```js-fehler  Programm, das absichtlich scheitert; angezeigt wird die echte letzte Zeile der Fehlermeldung.
# ```javascriptAusschnitt (wird nur auf gültige Schreibweise geprüft).  ```muster  Bauplan mit Platzhaltern.
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

HIER = os.path.dirname(os.path.abspath(__file__))

SKRIPT = os.path.join(HIER, "..", "..", "src", "JSLab.Engine", "Node", "ausfuehren.js")
NODE = os.environ.get("JSLAB_NODE") or "node"


class Ergebnis:
    def __init__(self, ok, aus, err):
        self.returncode, self.stdout, self.stderr = (0 if ok else 1), aus, err


def lauf(code, eingaben):
    """Wie in der App (ausfuehren.js), zusätzlich erscheint die Eingabe hinter der Frage wie in einer Konsole."""
    with open(SKRIPT, encoding="utf-8") as f:
        quelle = f.read()
    alt = "        throw e;\n    }\n    return zeile;\n}\n\nfunction ausgeben"
    assert alt in quelle
    quelle = quelle.replace(alt, "        throw e;\n    }\n    schreiben(zeile + \"\\n\");\n    return zeile;\n}\n\nfunction ausgeben")
    with tempfile.TemporaryDirectory(prefix="jstext-") as d:
        for name, inhalt in (("p.js", code), ("a.js", quelle)):
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write(inhalt)
        os.mkdir(os.path.join(d, "arbeit"))
        r = os.path.join(d, "e.json")
        p = subprocess.run([NODE, os.path.join(d, "a.js"), os.path.join(d, "p.js"), r], input="".join(x + "\n" for x in eingaben),
                           cwd=os.path.join(d, "arbeit"), capture_output=True, text=True, encoding="utf-8", timeout=20)
        aus = p.stdout.replace("\x1d", "")
        gelesen = aus.count("\x1e")
        aus = aus.replace("\x1e", "")
        with open(r, encoding="utf-8") as f:
            e = json.load(f)
        if e["art"] != "ok":
            letzte = e.get("traceback") or f"{e.get('typ')}: {e.get('text')}"
            return Ergebnis(False, aus, letzte)
        if gelesen != len(eingaben):
            return Ergebnis(False, aus, f"{len(eingaben)} Eingaben angegeben, {gelesen} gelesen")
        return Ergebnis(True, aus, "")


def syntax(code):
    with tempfile.TemporaryDirectory(prefix="jstext-") as d:
        datei = os.path.join(d, "p.js")
        with open(datei, "w", encoding="utf-8") as f:
            f.write(code)
        p = subprocess.run([NODE, "--check", datei], capture_output=True, text=True, encoding="utf-8")
        return "" if p.returncode == 0 else p.stderr.strip()[-200:]


def verarbeiten(lid, text, fehler):
    zeilen = text.split("\n")
    raus, i, n = [], 0, 0
    while i < len(zeilen):
        z = zeilen[i]
        if not z.startswith("```"):
            raus.append(z)
            i += 1
            continue
        art = z[3:].strip()
        j = i + 1
        while j < len(zeilen) and not zeilen[j].startswith("```"):
            j += 1
        if j >= len(zeilen):
            fehler.append(f"{lid}: Block ohne Ende")
            break
        code = "\n".join(zeilen[i + 1:j]) + "\n"
        i = j + 1
        raus += [z] + code.rstrip("\n").split("\n") + ["```"]
        n += 1
        if art == "javascript" and syntax(code):
            fehler.append(f"{lid} Block {n}: {syntax(code)}")
        if art not in ("js-run", "js-fehler"):
            continue
        ein = []
        if i < len(zeilen) and zeilen[i].strip() == "```eingabe":
            k = i + 1
            while not zeilen[k].startswith("```"):
                k += 1
            ein = zeilen[i + 1:k]
            raus += zeilen[i:k + 1]
            i = k + 1
        p = lauf(code, list(ein))
        if art == "js-run":
            if p.returncode != 0:
                fehler.append(f"{lid} Block {n} scheitert: {p.stderr.strip()[-300:]}")
            aus = p.stdout.rstrip("\n")
            if not aus:
                fehler.append(f"{lid} Block {n} gibt nichts aus")
            raus += ["```ausgabe", aus, "```"]
        else:
            if p.returncode == 0:
                fehler.append(f"{lid} Block {n} sollte scheitern, läuft aber")
            letzte = p.stderr.strip().split("\n")[-1] if p.stderr.strip() else ""
            if p.stdout.strip():
                raus += ["```ausgabe", p.stdout.rstrip("\n"), "```"]
            raus += ["```fehler", letzte, "```"]
    return "\n".join(raus).strip("\n")


def anwenden(lektionen):
    fehler, gefunden = [], set()
    nach_id = {l["id"]: l for l in lektionen}
    for pfad in sorted(glob.glob(os.path.join(HIER, "erklaerungen", "*.md"))):
        with open(pfad, encoding="utf-8") as f:
            inhalt = f.read()
        for teil in re.split(r"^=== ", inhalt, flags=re.M)[1:]:
            lid, rest = teil.split("\n", 1)
            lid = lid.strip()
            kopf, text = rest.split("\n---\n", 1) if "\n---\n" in "\n" + rest else ("", rest)
            if rest.startswith("---\n"):
                kopf, text = "", rest[4:]
            l = nach_id[lid]
            for z in kopf.split("\n"):
                if z.strip():
                    schluessel, wert = z.split(":", 1)
                    l[{"titel": "title", "intro": "intro", "note": "note"}[schluessel]] = wert.strip()
            l["explanation"] = verarbeiten(lid, text, fehler)
            gefunden.add(lid)
    return fehler, [l for l in nach_id if l not in gefunden]
