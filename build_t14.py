#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerador del index.html del Tema 14 (ETRIVIUM IAM) a partir de los .md.

Adaptado de build_t13.py. Parte del index.html existente como PLANTILLA y
regenera de forma quirúrgica las dos partes afectadas por el feedback de
revisión (falta la pestaña Índice):

  1. Pestaña CONTENIDO  -> reconvertida desde tema-14-contenido.md con un
     conversor md->HTML que SÍ respeta las listas anidadas (el bug original
     aplanaba todas las viñetas a un solo nivel, igual que en T13/T15).
  2. Pestaña ÍNDICE     -> NUEVA: se inyecta una pestaña que renderiza
     tema-14-indice.md (antes el .md existía pero no estaba cableado al HTML).

El resto (Inicio, Diagramas, Test + banco de preguntas, Casos, Validación,
Fuentes y el motor JS) se preserva intacto desde la plantilla. Además se bumpea
la versión visible v1.0 -> v1.1.

Es idempotente: re-ejecutarlo reconstruye Contenido e Índice desde los .md sin
duplicar nada.
"""
import re, html, os

BASE = os.path.dirname(os.path.abspath(__file__))
REV_DATE = "2026-07-21"


def read(name):
    with open(os.path.join(BASE, name), encoding="utf-8") as f:
        return f.read()


# ---------- Inline ----------
def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    # negrita ANTES que cursiva y no greedy: admite **negrita con *cursiva* dentro**
    # (fix de la serie a partir del T28, portado a los builders anteriores)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", t)
    return t


CALLOUTS = {
    "DATO CLAVE": "dato",
    "EJERCICIO RESUELTO": "ejercicio",
    "EJEMPLO DE APLICACIÓN EN EL AYTO": "ayto",
    "RELACIÓN CON OTROS TEMAS": "ref",
}


# ---------- Listas anidadas ----------
def build_list(items, i, indent, tag):
    """items: lista de (indent_en_espacios, texto). Emite <ul>/<ol> anidados
    según la indentación. Devuelve (html, siguiente_indice)."""
    out = f"<{tag}>"
    while i < len(items) and items[i][0] >= indent:
        ind, txt = items[i]
        if ind > indent:
            break  # defensivo: lo consume la recursión
        out += "<li>" + inline(txt)
        i += 1
        if i < len(items) and items[i][0] > indent:
            child, i = build_list(items, i, items[i][0], tag)
            out += child
        out += "</li>"
    out += f"</{tag}>"
    return out, i


def _indent_of(line):
    return len(line) - len(line.lstrip(" "))


# ---------- Conversor Markdown -> HTML ----------
def md_to_html(md, skip_h1=True, drop_header_blockquote=True):
    lines = md.split("\n")
    out = []
    i, n = 0, len(lines)
    header_bq_dropped = False
    while i < n:
        line = lines[i]
        s = line.strip()
        # bloque de código ```
        if s.startswith("```"):
            i += 1
            buf = []
            while i < n and lines[i].strip() != "```":
                buf.append(lines[i])
                i += 1
            i += 1  # salta el cierre ```
            code = html.escape("\n".join(buf))
            out.append(f"<pre><code>{code}</code></pre>")
            continue
        # regla horizontal
        if s == "---":
            out.append("<hr>")
            i += 1
            continue
        # encabezados
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            level = len(m.group(1))
            if level == 1 and skip_h1:
                i += 1
                continue
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        # tablas
        if s.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in header)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")
            continue
        # blockquote (callout o cita)
        if s.startswith(">"):
            bq = []
            while i < n and lines[i].strip().startswith(">"):
                bq.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            text = " ".join(x.strip() for x in bq if x.strip())
            if drop_header_blockquote and not header_bq_dropped and ("Título oficial" in text or "Versión" in text):
                header_bq_dropped = True
                continue
            cm = re.match(r"^\*\*\[([^\]]+)\]\*\*\s*(.*)$", text)
            if cm and cm.group(1) in CALLOUTS:
                cls = CALLOUTS[cm.group(1)]
                out.append(f'<div class="callout {cls}"><span class="kicker">{cm.group(1)}</span>{inline(cm.group(2))}</div>')
            else:
                out.append(f"<blockquote>{inline(text)}</blockquote>")
            continue
        # lista no ordenada (con anidamiento)
        if re.match(r"^\s*-\s+", line):
            items = []
            while i < n and re.match(r"^\s*-\s+", lines[i]):
                items.append((_indent_of(lines[i]), re.sub(r"^\s*-\s+", "", lines[i]).strip()))
                i += 1
            base = min(it[0] for it in items)
            h, _ = build_list(items, 0, base, "ul")
            out.append(h)
            continue
        # lista ordenada (con anidamiento)
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append((_indent_of(lines[i]), re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip()))
                i += 1
            base = min(it[0] for it in items)
            h, _ = build_list(items, 0, base, "ol")
            out.append(h)
            continue
        # línea en blanco
        if s == "":
            i += 1
            continue
        # párrafo
        para = [s]
        i += 1
        while i < n:
            nx = lines[i].strip()
            if nx == "" or nx.startswith(("#", "|", ">", "-", "---", "```")) or re.match(r"^\d+\.\s", nx):
                break
            para.append(nx)
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


# ---------- Índice (esquema jerárquico N / N.M / N.M.K) ----------
def indice_html(md):
    lines = md.split("\n")
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if s == "---" or s == "":
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1))
            if lvl == 1:  # título "# Tema 14 — Índice": se omite
                i += 1
                continue
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if s.startswith(">"):  # blockquote de cabecera del .md -> se omite
            while i < n and lines[i].strip().startswith(">"):
                i += 1
            continue
        # tabla "Conceptos clave"
        if s.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in header)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")
            continue
        # bloque de esquema: líneas numeradas N. / N.M. / N.M.K.
        is_outline = (re.match(r"^\d+\.\s+\*\*", line) or re.match(r"^\s+\d+\.\d+", line))
        if is_outline:
            entries = []  # (nivel, texto)
            while i < n:
                ln = lines[i]
                t = ln.strip()
                mt = re.match(r"^(\d+)\.\s+\*\*(.+?)\*\*\s*$", t)
                m2 = re.match(r"^(\d+)\.(\d+)\.(\d+)\.\s+(.*)$", t)
                m1 = re.match(r"^(\d+)\.(\d+)\.\s+(.*)$", t)
                if mt:
                    entries.append((1, f"<strong>{mt.group(1)}. {inline(mt.group(2))}</strong>"))
                elif m2:
                    entries.append((3, inline(f"{m2.group(1)}.{m2.group(2)}.{m2.group(3)}. {m2.group(4)}")))
                elif m1:
                    entries.append((2, inline(f"{m1.group(1)}.{m1.group(2)}. {m1.group(3)}")))
                elif t == "":
                    # un hueco en blanco no rompe el esquema
                    if i + 1 < n and (re.match(r"^\d+\.\s+\*\*", lines[i + 1]) or re.match(r"^\s+\d+\.\d+", lines[i + 1])):
                        i += 1
                        continue
                    break
                else:
                    break
                i += 1
            h, _ = build_outline(entries, 0, 1)
            out.append(f'<div class="indice-outline">{h}</div>')
            continue
        # texto suelto (notas en cursiva, etc.)
        out.append(f"<p>{inline(s)}</p>")
        i += 1
    return "\n".join(out)


def build_outline(entries, i, level):
    out = '<ol style="list-style:none">'
    while i < len(entries) and entries[i][0] >= level:
        lvl, txt = entries[i]
        if lvl > level:
            break
        out += "<li>" + txt
        i += 1
        if i < len(entries) and entries[i][0] > level:
            child, i = build_outline(entries, i, entries[i][0])
            out += child
        out += "</li>"
    out += "</ol>"
    return out, i


# ---------- Build ----------
def build():
    doc = read("index.html")

    contenido = md_to_html(read("tema-14-contenido.md"))
    indice = indice_html(read("tema-14-indice.md"))

    START = '<section id="tab-contenido" class="tab-content">'
    DIAG = '</section><section id="tab-diagramas"'
    if START not in doc or DIAG not in doc:
        raise SystemExit("No se encuentran los marcadores de las secciones Contenido/Diagramas.")

    pre, rest = doc.split(START, 1)
    _old, post = rest.split(DIAG, 1)

    new_middle = (
        START + "\n" + contenido + "\n"
        + '</section><section id="tab-indice" class="tab-content">\n'
        + '<hr>\n' + indice + "\n"
        + DIAG
    )
    doc = pre + new_middle + post

    # botón de pestaña Índice (tras Contenido), solo si no existe
    if 'data-tab="indice"' not in doc:
        doc = doc.replace(
            '<button class="tab-btn" data-tab="contenido">Contenido</button>',
            '<button class="tab-btn" data-tab="contenido">Contenido</button>'
            '<button class="tab-btn" data-tab="indice">Índice</button>',
            1,
        )

    # bump de versión v1.0 -> v1.1 (todas las apariciones de badge/footer/checklist)
    doc = doc.replace("v1.0", "v1.1")
    doc = doc.replace(
        "Piloto v1.1 · 2026-06-11 · Pendiente de validación",
        f"Piloto v1.1 · 2026-06-11 (rev. {REV_DATE}) · Pendiente de validación",
    )
    doc = doc.replace(
        "Tema 14 · v1.1 · 2026-06-11 · Generado desde los .md (sincronizado)",
        f"Tema 14 · v1.1 · rev. {REV_DATE} · Generado desde los .md (sincronizado)",
    )

    with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)

    indice_tab = 'data-tab="indice"' in doc
    # un <ul>/<ol> anidado aparece pegado a texto (no al inicio de bloque):
    nested = len(re.findall(r"[^>]<ul><li>", contenido)) + len(re.findall(r"[^>]<ol><li>", contenido))
    print(f"index.html regenerado: {len(doc)} bytes")
    print(f"  · Pestana Indice inyectada: {indice_tab}")
    print(f"  · Listas anidadas reales en Contenido: {nested}")
    print(f"  · Quedan 'v1.0': {doc.count('v1.0')} (debe ser 0)")


if __name__ == "__main__":
    build()
