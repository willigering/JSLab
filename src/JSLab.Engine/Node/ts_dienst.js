// JSLab – Autovervollständigung mit dem TypeScript Language Service.
// Läuft dauerhaft und spricht JSON-Zeilen (gleiches Protokoll wie der Jedi-Dienst von PythonLab):
//   {"id":1,"cmd":"complete","code":"...","line":3,"column":4}
//   {"id":2,"cmd":"describe","code":"...","line":3,"column":4,"name":"console"}
//   {"id":3,"cmd":"ping"}
// line ist 1-basiert, column 0-basiert, am Anfang des aktuellen Wortes.
// Copyright (c) 2026 Willi Gering, Gering Digital – MIT-Lizenz
"use strict";

const fs = require("fs");
const path = require("path");

function typescriptLaden() {
    const versuche = [];
    if (process.env.JSLAB_TYPESCRIPT) versuche.push(process.env.JSLAB_TYPESCRIPT);
    versuche.push(path.join(path.dirname(process.execPath), "node_modules", "typescript"));
    versuche.push("typescript");
    let letzter = "TypeScript wurde nicht gefunden";
    for (const ort of versuche) {
        try { return require(ort); }
        catch (e) { letzter = e.message; }
    }
    const fehler = new Error(letzter);
    fehler.ladeFehler = true;
    throw fehler;
}

let ts = null;
let ladeFehler = null;
try { ts = typescriptLaden(); }
catch (e) { ladeFehler = "TypeScript nicht verfügbar: " + e.message; }

const DATEI = "programm.js";
const LIB = "jslab-lib.d.ts";
const LIB_TEXT = `
declare function input(frage?: string): string;
interface Console {
  log(...daten: any[]): void;
  error(...daten: any[]): void;
  warn(...daten: any[]): void;
}
declare const console: Console;
interface DateiSystem {
  readFileSync(pfad: string, kodierung?: string): string;
  writeFileSync(pfad: string, inhalt: string): void;
  existsSync(pfad: string): boolean;
}
declare function require(modul: "fs"): DateiSystem;
`;

const MAX = 400;
let code = "";
let version = 0;
let dienst = null;
let letzterEintrag = new Map();

function art(kind) {
    const k = String(kind || "");
    if (k === "keyword") return "keyword";
    if (k === "parameter") return "param";
    if (k === "class" || k === "interface") return "class";
    if (k === "module" || k === "external module name") return "module";
    if (k === "method" || k === "member") return "function";
    if (k === "property" || k === "getter" || k === "setter") return "property";
    if (k === "function" || k === "local function" || k === "const") return k === "const" ? "statement" : "function";
    if (/var|let|alias|enum|local/.test(k)) return "statement";
    return "statement";
}

function eigeneNamen() {
    const menge = new Set();
    const sf = sicherstellen().getProgram().getSourceFile(DATEI);
    if (!sf) return menge;
    function merken(name) {
        if (name && ts.isIdentifier(name)) menge.add(name.text);
    }
    function walk(node) {
        if (ts.isVariableDeclaration(node) || ts.isFunctionDeclaration(node) || ts.isClassDeclaration(node)
            || ts.isParameter(node) || ts.isBindingElement(node)) merken(node.name);
        ts.forEachChild(node, walk);
    }
    walk(sf);
    return menge;
}

function offset(zeile, spalte) {
    const zeilen = code.split("\n");
    let pos = 0;
    for (let i = 0; i < zeile - 1 && i < zeilen.length; i++) pos += zeilen[i].length + 1;
    return pos + spalte;
}

function hostBauen() {
    const libOrdner = path.dirname(require.resolve(process.env.JSLAB_TYPESCRIPT || "typescript"));
    const optionen = {
        allowJs: true,
        checkJs: false,
        target: ts.ScriptTarget.ES2022,
        module: ts.ModuleKind.CommonJS,
        lib: ["lib.es2022.d.ts"],
        strict: false,
        noEmit: true,
    };
    return {
        getCompilationSettings: () => optionen,
        getScriptFileNames: () => [DATEI, LIB],
        getScriptVersion: (name) => (name === DATEI ? String(version) : "1"),
        getScriptSnapshot: (name) => {
            if (name === DATEI) return ts.ScriptSnapshot.fromString(code);
            if (name === LIB) return ts.ScriptSnapshot.fromString(LIB_TEXT);
            const text = ts.sys.readFile(name);
            return text === undefined ? undefined : ts.ScriptSnapshot.fromString(text);
        },
        getScriptKind: (name) => (name === DATEI ? ts.ScriptKind.JS : ts.ScriptKind.TS),
        getCurrentDirectory: () => libOrdner,
        getDefaultLibFileName: (o) => path.join(libOrdner, ts.getDefaultLibFileName(o)),
        fileExists: ts.sys.fileExists,
        readFile: ts.sys.readFile,
        readDirectory: ts.sys.readDirectory,
        directoryExists: ts.sys.directoryExists,
        getDirectories: ts.sys.getDirectories,
    };
}

function sicherstellen() {
    if (!dienst) dienst = ts.createLanguageService(hostBauen());
    return dienst;
}

function eintraege(zeile, spalte) {
    version++;
    const pos = offset(zeile, spalte);
    const liste = sicherstellen().getCompletionsAtPosition(DATEI, pos, {
        includeCompletionsForModuleExports: false,
        includeCompletionsWithInsertText: false,
    });
    letzterEintrag = new Map();
    const eigene = eigeneNamen();
    const ergebnis = [];
    if (!liste) return ergebnis;
    for (const e of liste.entries) {
        if (!e.name || e.name.startsWith("jslab")) continue;
        if (letzterEintrag.has(e.name)) continue;
        letzterEintrag.set(e.name, e);
        const typ = art(e.kind);
        ergebnis.push({ name: e.name, type: typ, own: typ !== "keyword" && eigene.has(e.name) });
    }
    const eigeneZuerst = ergebnis.filter((e) => e.own).concat(ergebnis.filter((e) => !e.own));
    return eigeneZuerst.slice(0, MAX);
}

function beschreiben(zeile, spalte, name) {
    eintraege(zeile, spalte);
    const e = letzterEintrag.get(name);
    if (!e) return name;
    const pos = offset(zeile, spalte);
    try {
        const details = sicherstellen().getCompletionEntryDetails(DATEI, pos, e.name, {}, e.source, {}, e.data);
        const kopf = details ? ts.displayPartsToString(details.displayParts) : e.name;
        const doc = details ? ts.displayPartsToString(details.documentation).trim() : "";
        const kurz = doc.split("\n\n")[0].slice(0, 400);
        return (kopf + (kurz ? "\n" + kurz : "")).trim();
    } catch {
        return e.name;
    }
}

function antworten(a) {
    const antwort = { id: a.id };
    if (a.cmd === "ping") {
        antwort.ok = ts !== null;
        if (ladeFehler) antwort.error = ladeFehler;
        return antwort;
    }
    if (!ts) {
        antwort.ok = false;
        antwort.error = ladeFehler;
        return antwort;
    }
    code = String(a.code || "").replace(/\r\n/g, "\n");
    if (a.cmd === "describe") {
        antwort.ok = true;
        antwort.text = beschreiben(a.line, a.column, a.name);
        return antwort;
    }
    antwort.ok = true;
    antwort.items = eintraege(a.line, a.column);
    return antwort;
}

function main() {
    const rest = [];
    process.stdin.setEncoding("utf8");
    process.stdin.on("data", (chunk) => {
        const teile = (rest.join("") + chunk).split("\n");
        rest.length = 0;
        rest.push(teile.pop());
        for (const zeile of teile) {
            if (!zeile.trim()) continue;
            let a;
            try { a = JSON.parse(zeile); }
            catch { continue; }
            let antwort;
            try { antwort = antworten(a); }
            catch (e) { antwort = { id: a.id, ok: false, error: e.name + ": " + e.message }; }
            process.stdout.write(JSON.stringify(antwort) + "\n");
        }
    });
}

main();
