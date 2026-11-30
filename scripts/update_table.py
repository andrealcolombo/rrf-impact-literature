#!/usr/bin/env python3
"""Append new entries to the RRF impact literature table without touching existing rows.

Usage:
    python3 scripts/update_table.py new_entries.json

- data/rrf_impact_literature.xlsx is the master file. Existing rows (including any
  manual edits or added rows by colleagues) are never modified or deleted.
- New entries are skipped if their DOI/link or normalised title already exists.
- data/rrf_impact_literature.md (a browsable copy) is regenerated from the xlsx.
"""
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data" / "rrf_impact_literature.xlsx"
MD = ROOT / "data" / "rrf_impact_literature.md"
SHEET = "Literature"

COLUMNS = [
    "Title", "Author(s)", "Year", "Journal / series", "Link",
    "Abstract (what it is about)", "Main conclusions", "Type",
    "Scope (cross-country / country)", "Language", "Date added",
    "Verification note", "Colleague notes",
]
KEYS = [
    "title", "authors", "year", "journal", "link", "abstract", "conclusions",
    "type", "scope", "language", "date_added", "verification", "notes",
]
TYPE_ORDER = {"Peer-reviewed article": 0, "Working paper": 1,
              "Policy brief / report": 2, "Press / magazine (data-based)": 3}
WIDTHS = [45, 28, 7, 28, 40, 60, 60, 18, 22, 11, 12, 30, 30]


def norm(text):
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", text.lower())


def link_key(link):
    link = str(link or "").strip().lower()
    link = re.sub(r"^https?://(www\.)?", "", link)
    return link.rstrip("/")


def new_workbook():
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET
    ws.append(COLUMNS)
    return wb


def style(ws):
    header_fill = PatternFill("solid", fgColor="1F3864")
    for i, cell in enumerate(ws[1]):
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[cell.column_letter].width = WIDTHS[i] if i < len(WIDTHS) else 20
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "B2"
    ref = f"A1:{ws.cell(row=1, column=ws.max_column).column_letter}{ws.max_row}"
    if "LitTable" in ws.tables:
        ws.tables["LitTable"].ref = ref
    else:
        t = Table(displayName="LitTable", ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
        ws.add_table(t)


def write_markdown(ws):
    header = [c.value for c in ws[1]]
    idx = {h: i for i, h in enumerate(header)}
    rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if any(r)]

    def cell(r, col):
        i = idx.get(col)
        v = "" if i is None or r[i] is None else str(r[i])
        return v.replace("|", "\\|").replace("\n", " ")

    out = ["# RRF impact literature", "",
           f"Browsable copy of `rrf_impact_literature.xlsx` ({len(rows)} items). "
           "The Excel file is the master; edit there.", ""]
    groups = {}
    for r in rows:
        groups.setdefault(cell(r, "Type") or "Other", []).append(r)
    for typ in sorted(groups, key=lambda t: TYPE_ORDER.get(t, 9)):
        out += [f"## {typ} ({len(groups[typ])})", "",
                "| Title | Author(s) | Year | Journal / series | Scope | Main conclusions |",
                "|---|---|---|---|---|---|"]
        def year_num(r):
            m = re.search(r"\d{4}", str(r[idx["Year"]] or ""))
            return int(m.group()) if m else 0
        for r in sorted(groups[typ], key=year_num, reverse=True):
            link = cell(r, "Link")
            title = f"[{cell(r, 'Title')}]({link})" if link else cell(r, "Title")
            out.append(f"| {title} | {cell(r, 'Author(s)')} | {cell(r, 'Year')} | "
                       f"{cell(r, 'Journal / series')} | {cell(r, 'Scope (cross-country / country)')} | "
                       f"{cell(r, 'Main conclusions')} |")
        out.append("")
    MD.write_text("\n".join(out), encoding="utf-8")


def main(path):
    entries = json.loads(Path(path).read_text(encoding="utf-8"))
    wb = load_workbook(XLSX) if XLSX.exists() else new_workbook()
    ws = wb[SHEET]
    header = [c.value for c in ws[1]]
    # Colleagues may add columns: keep them; only fill the ones we know.
    col_of = {h: i for i, h in enumerate(header)}
    for c in COLUMNS:
        if c not in col_of:
            ws.cell(row=1, column=len(header) + 1, value=c)
            header.append(c)
            col_of[c] = len(header) - 1

    seen_titles, seen_links = set(), set()
    for r in ws.iter_rows(min_row=2, values_only=True):
        seen_titles.add(norm(r[col_of["Title"]]))
        seen_links.add(link_key(r[col_of["Link"]]))

    added = 0
    for e in entries:
        if norm(e["title"]) in seen_titles or (e.get("link") and link_key(e["link"]) in seen_links):
            continue
        e.setdefault("date_added", date.today().isoformat())
        row = [None] * len(header)
        for col, key in zip(COLUMNS, KEYS):
            row[col_of[col]] = e.get(key, "")
        ws.append(row)
        seen_titles.add(norm(e["title"]))
        seen_links.add(link_key(e.get("link")))
        added += 1

    style(ws)
    wb.save(XLSX)
    write_markdown(ws)
    print(f"Added {added} new entries; table now has {ws.max_row - 1} rows.")


if __name__ == "__main__":
    main(sys.argv[1])
