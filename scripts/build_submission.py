#!/usr/bin/env python3
"""Fill the official MecCog submission template from data/h1_findings.json.

Usage:
    python scripts/build_submission.py TEMPLATE.xlsx data/h1_findings.json OUT.xlsx COMMIT_SHA

The JSON holds the hypothesis, the Method sheet values, and an ordered list of
papers (most relevant first), each with its findings. Paper and finding IDs
(P1, P1.F1, ...) are assigned here from the order, so reordering papers in the
JSON renumbers the sheet consistently.
"""
import json
import sys

from openpyxl import load_workbook
from openpyxl.styles import Alignment

PAPER_COLS = {"doi": 2, "source_type": 3, "pmid": 4}
FINDING_COLS = [
    ("description", 6), ("quote", 7), ("summary", 8), ("relevance", 9),
    ("system", 10), ("location", 11), ("effect_size", 12),
    ("effect_size_prov", 13), ("p_value", 14), ("p_value_prov", 15),
    ("sample_size", 16), ("sample_size_prov", 17),
    ("directness_class", 18), ("directness_strength", 19),
]
METHOD_ROWS = ["team", "team_leader", "team_leader_email", "method_url",
               "commit_sha", "who_did_the_work", "model_and_version"]
NO_VALUE = {"not_found_in_source", "full_text_unavailable", "ambiguous_panel"}


def check_finding(pid, f):
    """Catch the mistakes the validator would reject, with the paper context."""
    for k, _ in FINDING_COLS:
        if f.get(k) in (None, ""):
            raise SystemExit(f"{pid}: finding missing '{k}': {f.get('description')}")
    for stat in ("effect_size", "p_value", "sample_size"):
        prov = f[stat + "_prov"]
        if prov in NO_VALUE and str(f[stat]).upper() != "N/A":
            raise SystemExit(f"{pid}: {stat}={f[stat]!r} but provenance {prov}")
    if f["p_value_prov"] == "estimated_from_figure":
        raise SystemExit(f"{pid}: P value may not be estimated from a figure")
    if len(str(f["quote"]).split()) > 15 and f["quote"] != "N/A":
        raise SystemExit(f"{pid}: quote longer than 15 words: {f['quote']}")


def main(template, data_path, out, sha=None):
    data = json.load(open(data_path, encoding="utf-8"))
    if sha:
        data["method"]["commit_sha"] = sha
    if data["method"]["commit_sha"] == "FILLED_AT_BUILD_TIME":
        raise SystemExit("pass the commit SHA as the 4th argument")
    wb = load_workbook(template)
    ws = wb["Submission"]
    ws.cell(row=2, column=1, value=data["hypothesis"])

    wrap = Alignment(wrap_text=True, vertical="top")
    r = 3
    for i, paper in enumerate(data["papers"], start=1):
        pid = f"P{i}"
        ws.cell(row=r, column=PAPER_COLS["doi"], value=paper["doi"])
        ws.cell(row=r, column=PAPER_COLS["source_type"], value=paper["source_type"])
        ws.cell(row=r, column=PAPER_COLS["pmid"], value=str(paper["pmid"]))
        ws.cell(row=r, column=5, value=pid)
        r += 1
        if not paper["findings"]:
            raise SystemExit(f"{pid} ({paper['pmid']}) has no findings; drop it")
        for j, f in enumerate(paper["findings"], start=1):
            check_finding(pid, f)
            ws.cell(row=r, column=5, value=f"{pid}.F{j}")
            for key, col in FINDING_COLS:
                v = f[key]
                if key == "relevance":
                    v = float(v)
                elif key == "directness_class":
                    v = str(v)
                c = ws.cell(row=r, column=col, value=v)
                c.alignment = wrap
            r += 1

    ms = wb["Method"]
    for row, key in enumerate(METHOD_ROWS, start=1):
        ms.cell(row=row, column=2, value=data["method"][key])

    wb.save(out)
    n_f = sum(len(p["findings"]) for p in data["papers"])
    print(f"wrote {out}: {len(data['papers'])} papers, {n_f} findings")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
