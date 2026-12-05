// JSLab – führt den Code des Nutzers mit Node.js aus (wird von der App gestartet).
// Aufruf:  node ausfuehren.js <codedatei> <ergebnisdatei>
//          node ausfuehren.js --syntax          (Code über stdin, JSON-Liste der Syntaxfehler)
//          node ausfuehren.js --terminal <codedatei>
// Protokoll auf stdout (für die App unsichtbar):
//   \x1d  = Code ist syntaktisch in Ordnung, das Programm startet jetzt
//   \x1e  = input() wartet auf eine Zeile (die App schickt sie über stdin)
// Das Ergebnis steht danach als JSON in <ergebnisdatei>.
// Copyright (c) 2026 Willi Gering, Gering Digital – MIT-Lizenz
"use strict";

const fs = require("fs");
const vm = require("vm");
const path = require("path");
const util = require("util");

const DATEI = "programm.js";
const START = "\x1d";
const EINGABE = "\x1e";

function schreiben(text) {
    fs.writeSync(1, String(text));
}

function zeileLesen() {
    const chunk = Buffer.alloc(1);
    const teile = [];
    while (true) {
        let n;
        try {
            n = fs.readSync(0, chunk, 0, 1, null);
        } catch (e) {
            if (e && e.code === "EAGAIN") continue;
            throw e;
        }
        if (n === 0) return null;
        const b = chunk[0];
        if (b === 10) break;
        if (b !== 13) teile.push(b);
    }
    return Buffer.from(teile).toString("utf8");
}

function input(prompt) {
    if (prompt !== undefined && prompt !== null && prompt !== "") schreiben(String(prompt));
    schreiben(EINGABE);
    const zeile = zeileLesen();
    if (zeile === null) {
        const e = new Error("EOF when reading a line");
        e.name = "EOFError";
        throw e;
    }
    return zeile;
}

function ausgeben(...args) {
    schreiben(util.format(...args) + "\n");
}

function zufall(startwert) {
    let s = startwert >>> 0;
    return function () {
        s = (s + 0x6d2b79f5) >>> 0;
        let t = Math.imul(s ^ (s >>> 15), 1 | s);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
}

function sicher(arbeit) {
    function aufloesen(name) {
        const basis = path.resolve(arbeit);
        const ziel = path.resolve(basis, String(name));
        const relativ = path.relative(basis, ziel);
        if (relativ.startsWith("..") || path.isAbsolute(relativ)) {
            throw new Error("Dateizugriff nur im Arbeitsordner: " + name);
        }
        return ziel;
    }
    return {
        readFileSync(name, kodierung) {
            return fs.readFileSync(aufloesen(name), kodierung || "utf8");
        },
        writeFileSync(name, inhalt) {
            const ziel = aufloesen(name);
            fs.mkdirSync(path.dirname(ziel), { recursive: true });
            fs.writeFileSync(ziel, inhalt);
        },
        existsSync(name) {
            return fs.existsSync(aufloesen(name));
        },
    };
}

function syntaxInfo(fehler) {
    const stapel = String(fehler && fehler.stack || "");
    const treffer = /programm\.js:(\d+)(?::(\d+))?/.exec(stapel);
    return {
        art: "syntax",
        typ: "SyntaxError",
        text: (fehler && fehler.message) || String(fehler),
        zeile: treffer ? Number(treffer[1]) : 0,
        spalte: treffer && treffer[2] ? Number(treffer[2]) : 1,
    };
}

function traceback(fehler, zeilen) {
    const stapel = String(fehler && fehler.stack || "");
    const rahmen = [];
    const re = /at (?:(.+?) \()?programm\.js:(\d+):\d+\)?/g;
    let m;
    while ((m = re.exec(stapel))) {
        const name = m[1] && m[1] !== "evalmachine.<anonymous>" ? m[1] : "";
        rahmen.push({ zeile: Number(m[2]), name });
    }
    rahmen.reverse();
    const teile = [];
    if (rahmen.length) {
        teile.push("Traceback (letzter Aufruf zuletzt):");
        for (const f of rahmen) {
            const ort = f.name ? `, in ${f.name}` : "";
            teile.push(`  Zeile ${f.zeile}${ort}`);
            if (f.zeile >= 1 && f.zeile <= zeilen.length && zeilen[f.zeile - 1].trim()) {
                teile.push("    " + zeilen[f.zeile - 1].trim());
            }
        }
    }
    const name = (fehler && fehler.name) || "Error";
    const meldung = fehler && fehler.message ? String(fehler.message) : "";
    teile.push(meldung && !meldung.startsWith(name) ? `${name}: ${meldung}` : (meldung || name));
    return { text: teile.join("\n"), zeile: rahmen.length ? rahmen[rahmen.length - 1].zeile : null };
}

function umgebung(arbeit) {
    const math = Object.create(Math);
    math.random = zufall(1);
    const sandbox = {
        console: { log: ausgeben, error: ausgeben, warn: ausgeben, info: ausgeben },
        Math: math,
        JSON, Number, String, Boolean, Array, Object, Date, RegExp, Map, Set, WeakMap, WeakSet,
        Promise, Symbol, BigInt, parseInt, parseFloat, isNaN, isFinite, NaN, Infinity, undefined,
        Error, TypeError, RangeError, ReferenceError, SyntaxError, URIError, EvalError,
        input,
        require(name) {
            if (name === "fs") return sicher(arbeit);
            throw new Error("Dieses Modul gibt es in JSLab nicht: " + name);
        },
    };
    sandbox.globalThis = sandbox;
    sandbox.global = sandbox;
    return vm.createContext(sandbox);
}

function lesen(pfad) {
    return fs.readFileSync(pfad, "utf8").replace(/^\uFEFF/, "");
}

function speichern(pfad, wert) {
    try { fs.writeSync(1, ""); } catch { /* stdout ist schon offen */ }
    fs.writeFileSync(pfad, JSON.stringify(wert));
}

function syntaxPruefen(code) {
    try {
        new vm.Script(code, { filename: DATEI });
        return null;
    } catch (e) {
        return syntaxInfo(e);
    }
}

function lauf(codepfad, ergebnispfad) {
    const code = lesen(codepfad);
    const zeilen = code.split(/\r?\n/);
    const syntax = syntaxPruefen(code);
    if (syntax) {
        speichern(ergebnispfad, syntax);
        return;
    }
    const arbeit = process.cwd();
    const ctx = umgebung(arbeit);
    schreiben(START);
    let ergebnis = { art: "ok", warnungen: [] };
    try {
        vm.runInContext(code, ctx, { filename: DATEI });
    } catch (e) {
        const tb = traceback(e, zeilen);
        ergebnis = {
            art: "fehler",
            typ: (e && e.name) || "Error",
            text: (e && e.message) || String(e),
            zeile: tb.zeile,
            traceback: tb.text,
            warnungen: [],
        };
    }
    speichern(ergebnispfad, ergebnis);
}

function terminal(codepfad) {
    try {
        process.title = "JSLab – Programmausgabe";
    } catch { /* egal */ }
    const code = lesen(codepfad);
    const zeilen = code.split(/\r?\n/);
    const syntax = syntaxPruefen(code);
    if (syntax) {
        console.log(`${syntax.typ} in Zeile ${syntax.zeile}: ${syntax.text}`);
        process.exitCode = 1;
        return;
    }
    const ctx = umgebung(process.cwd());
    // Im echten Terminal ist input() die normale Zeile, nicht das Marker-Protokoll.
    ctx.input = function (prompt) {
        if (prompt) process.stdout.write(String(prompt));
        const zeile = zeileLesen();
        if (zeile === null) {
            const e = new Error("EOF when reading a line");
            e.name = "EOFError";
            throw e;
        }
        return zeile;
    };
    ctx.console = console;
    try {
        vm.runInContext(code, ctx, { filename: DATEI });
    } catch (e) {
        const tb = traceback(e, zeilen);
        console.error(tb.text);
        process.exitCode = 1;
    }
}

function main() {
    const args = process.argv.slice(2);
    if (args[0] === "--syntax") {
        const code = fs.readFileSync(0, "utf8");
        const syntax = syntaxPruefen(code);
        process.stdout.write(syntax
            ? JSON.stringify([{ zeile: syntax.zeile, spalte: syntax.spalte, typ: syntax.typ, text: syntax.text }])
            : "[]");
        return;
    }
    if (args[0] === "--terminal") {
        terminal(args[1]);
        return;
    }
    lauf(args[0], args[1]);
}

main();
