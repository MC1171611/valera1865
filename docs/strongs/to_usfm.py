#!/usr/bin/env python3
"""Make Strong's-tagged USFM 3 for Paratext from RV1865.wpl.xlsx.

    python3 docs/strongs/to_usfm.py            # every book in BOOKS
    python3 docs/strongs/to_usfm.py MAT        # one book

Reads the spreadsheet (word rows, WJ marks, numbers) and USFM/ (everything else).
Writes docs/strongs/paratext/. Never writes to USFM/, which the websites build from.

A book is only written if removing the tags gives back the USFM/ file exactly.
Needs openpyxl.
"""
import re
import sys
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
USFM = HERE.parent.parent / 'USFM'
OUT = HERE / 'paratext'
BOOKS = {'MAT': '41MATESrv1865.SFM', '2JN': '642JNESrv1865.SFM'}

# Leading and trailing punctuation stays outside \w (CONVENTIONS.md, section 11).
EDGES = re.compile(r'^([¿¡(\[]*)(.*?)([.,;:?!)\]]*)$', re.S)


def nest(text):
    r"""\add x\add* -> \+add x\+add*"""
    return re.sub(r'\\([a-z]+\d*\*?)', r'\\+\1', text)


def word(text, numbers, in_wj):
    if not numbers:
        return nest(text) if in_wj else text
    if not all(isinstance(n, int) and 1 <= n <= 5624 for n in numbers):
        raise ValueError(f'bad number {numbers} on {text!r}')
    before, core, after = EDGES.match(text).groups()
    if not core:
        raise ValueError(f'number on punctuation only: {text!r}')
    w = r'\+w' if in_wj else r'\w'
    strong = ','.join(f'G{n}' for n in numbers)
    return f'{before}{w} {nest(core)}|strong="{strong}"{w}*{after}'


def verse(rows):
    """rows: (wj, text, numbers). \\wj opens and closes inside the verse."""
    out, open_wj = [], False
    for i, (wj, text, numbers) in enumerate(rows):
        s = word(text, numbers, wj)
        if wj and not open_wj:
            s = r'\wj ' + s
        if wj and not (i + 1 < len(rows) and rows[i + 1][0]):
            s += r'\wj*'
        open_wj = wj
        out.append(s)
    return ' '.join(out)


def strip_tags(usfm):
    usfm = re.sub(r'\|strong="[^"]*"', '', usfm)
    usfm = re.sub(r'\\\+?(?:w|wj)\*', '', usfm)
    usfm = re.sub(r'\\\+?(?:w|wj) ', '', usfm)
    return usfm.replace('\\+', '\\')


def convert(book):
    source = (USFM / BOOKS[book]).read_bytes().decode('utf-8')
    lines = source.split('\r\n')
    sheet = openpyxl.load_workbook(HERE / 'RV1865.wpl.xlsx', data_only=True)[book]
    verses = []                       # one list of rows per structural line
    for row in sheet.iter_rows(min_row=2, values_only=True):
        _, wj, marker, text, *numbers = row
        if marker:
            verses.append((marker, []))
        elif text is not None:
            verses[-1][1].append((bool(wj), str(text), [n for n in numbers if n is not None]))

    if len(verses) != len(lines) - 1 or lines[-1] != '':
        raise SystemExit(f'{book}: spreadsheet and USFM have different lines')
    out = []
    for (marker, rows), line in zip(verses, lines):
        # Lines without words (\id, \toc, \c...) come from USFM/, not from the spreadsheet.
        out.append(f'{marker} {verse(rows)}' if rows else line)
    tagged = '\r\n'.join(out) + '\r\n'

    if strip_tags(tagged) != source:
        for a, b in zip(strip_tags(tagged).split('\r\n'), lines):
            if a != b:
                print(f'- {b}\n+ {a}', file=sys.stderr)
        raise SystemExit(f'{book}: the text differs from USFM/; nothing written')
    OUT.mkdir(exist_ok=True)
    name = BOOKS[book].replace('.SFM', '-strongs.SFM')
    (OUT / name).write_bytes(tagged.encode('utf-8'))
    n = len(re.findall(r'\\\+?w ', tagged))
    print(f'{book}: {n} tagged words, {tagged.count(chr(92) + "wj ")} \\wj spans, text identical -> {OUT.name}/{name}')


if __name__ == '__main__':
    for b in sys.argv[1:] or BOOKS:
        convert(b)
