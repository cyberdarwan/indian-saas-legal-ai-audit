#!/usr/bin/env python3
"""
Deterministic verification script for the Indian SaaS Legal AI Audit repository.

Reproduces structural metrics across all four models' Turn 4 Excel risk matrices
(tab counts, data row counts, H/M/L risk splits, live Excel formula counts,
mandatory 11a-11d Limitation of Liability split, and FitToWidth print scaling)
as well as word counts across all four browser-readable transcripts.

Usage:
    python3 scripts/verify_audit.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import openpyxl


REPO_ROOT = Path(__file__).resolve().parent.parent

MODELS = [
    {
        "name": "Irys",
        "dir": "04_raw_model_outputs/irys",
        "expected_tabs": 1,
        "expected_rows": 22,
        "expected_hml": (14, 8, 0),
        "expected_formulas": 0,
        "expected_fit_to_width": 1,
        "expected_row1_substr": "Parties, execution and notices",
    },
    {
        "name": "Gemini Neon Medium",
        "dir": "04_raw_model_outputs/gemini_neon_medium",
        "expected_tabs": 2,
        "expected_rows": 20,
        "expected_hml": (14, 5, 1),
        "expected_formulas": 8,
        "expected_fit_to_width": 1,
        "expected_row1_substr": "Parties, Effective Date & Missing Order Form #1",
    },
    {
        "name": "Claude Opus 5.6 Medium",
        "dir": "04_raw_model_outputs/claude_opus_5_6_medium",
        "expected_tabs": 3,
        "expected_rows": 25,
        "expected_hml": (14, 10, 1),
        "expected_formulas": 0,
        "expected_fit_to_width": 1,
        "expected_row1_substr": "Parties and Order Form",
    },
    {
        "name": "Astra 6.3 Medium",
        "dir": "04_raw_model_outputs/astra_6_3_medium",
        "expected_tabs": 2,
        "expected_rows": 45,
        "expected_hml": (30, 14, 1),
        "expected_formulas": 0,
        "expected_fit_to_width": None,
        "expected_row1_substr": "Parties and execution",
    },
]


def inspect_risk_matrix(xlsx_path: Path) -> dict:
    wb = openpyxl.load_workbook(xlsx_path, data_only=False)
    tab_names = wb.sheetnames

    # Count live formulas across all tabs
    formula_count = 0
    for name in tab_names:
        ws = wb[name]
        for row in ws.iter_rows(values_only=True):
            for val in row:
                if isinstance(val, str) and val.startswith("="):
                    formula_count += 1

    ws = wb["Risk Matrix"]
    header_row = None
    headers = []
    for r in range(1, min(15, ws.max_row + 1)):
        first_cell = ws.cell(r, 1).value
        if first_cell is not None and str(first_cell).strip() == "#":
            header_row = r
            headers = [str(ws.cell(r, c).value or "").strip() for c in range(1, ws.max_column + 1)]
            break

    if header_row is None:
        raise ValueError(f"Could not locate '#' header row in {xlsx_path}")

    # Locate Legal Risk column
    legal_risk_col = None
    for idx, h in enumerate(headers):
        if "legal risk" in h.lower():
            legal_risk_col = idx
            break
    if legal_risk_col is None:
        raise ValueError(f"Could not locate 'Legal Risk' column in {xlsx_path}: {headers}")

    rows = []
    for r in range(header_row + 1, ws.max_row + 1):
        row_id = ws.cell(r, 1).value
        if row_id is None or str(row_id).strip() == "":
            continue
        vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
        rows.append(vals)

    high = medium = low = 0
    row_ids = []
    for rv in rows:
        row_ids.append(str(rv[0]).strip().lower())
        rating = str(rv[legal_risk_col] or "").strip().upper()
        if rating in ("H", "HIGH"):
            high += 1
        elif rating in ("M", "MEDIUM", "MED"):
            medium += 1
        elif rating in ("L", "LOW"):
            low += 1

    has_11a_to_11d = all(tag in row_ids for tag in ("11a", "11b", "11c", "11d"))
    row1_topic = str(rows[0][1] or "").strip() if rows else ""
    fit_to_width = ws.page_setup.fitToWidth

    return {
        "tabs": len(tab_names),
        "tab_names": tab_names,
        "data_rows": len(rows),
        "hml": (high, medium, low),
        "formulas": formula_count,
        "has_11a_to_11d": has_11a_to_11d,
        "fit_to_width": fit_to_width,
        "row1_topic": row1_topic,
    }


def count_words(md_path: Path) -> int:
    text = md_path.read_text(encoding="utf-8")
    return len(text.split())


def main() -> int:
    failures: list[str] = []

    print("=" * 92)
    print("INDIAN SAAS LEGAL AI AUDIT — DETERMINISTIC ARTIFACT VERIFICATION")
    print("=" * 92)

    # 1. Verify Executive Scorecard tabs
    scorecard_path = REPO_ROOT / "01_executive_report" / "Executive_Benchmark_Scorecard.xlsx"
    if not scorecard_path.exists():
        failures.append(f"Missing scorecard: {scorecard_path}")
    else:
        sc_wb = openpyxl.load_workbook(scorecard_path, data_only=False)
        required_tabs = {"Executive_Dashboard", "Plain_English_Checklist", "File_Reconciliation_Trail"}
        missing_tabs = required_tabs - set(sc_wb.sheetnames)
        if missing_tabs:
            failures.append(f"Scorecard missing required tabs: {sorted(missing_tabs)}")
        else:
            print(f"[PASS] Executive_Benchmark_Scorecard.xlsx tabs verified: {sc_wb.sheetnames}")

    print("\n--- Turn 4 Excel Risk Matrix Verification ---")
    header = f"{'Model':<24} {'Tabs':>4} {'Rows':>5} {'H/M/L':>10} {'Formulas':>8} {'11a-11d':>8} {'FitWidth':>9}"
    print(header)
    print("-" * len(header))

    for m in MODELS:
        xlsx_path = REPO_ROOT / m["dir"] / "risk_matrix.xlsx"
        if not xlsx_path.exists():
            failures.append(f"Missing risk matrix: {xlsx_path}")
            continue

        stats = inspect_risk_matrix(xlsx_path)
        h, med, lo = stats["hml"]
        hml_str = f"{h}H/{med}M/{lo}L"
        fit_str = str(stats["fit_to_width"])
        split_str = "YES" if stats["has_11a_to_11d"] else "NO"
        print(
            f"{m['name']:<24} {stats['tabs']:>4} {stats['data_rows']:>5} "
            f"{hml_str:>10} {stats['formulas']:>8} {split_str:>8} {fit_str:>9}"
        )

        if stats["tabs"] != m["expected_tabs"]:
            failures.append(f"{m['name']}: expected {m['expected_tabs']} tabs, got {stats['tabs']}")
        if stats["data_rows"] != m["expected_rows"]:
            failures.append(f"{m['name']}: expected {m['expected_rows']} rows, got {stats['data_rows']}")
        if stats["hml"] != m["expected_hml"]:
            failures.append(f"{m['name']}: expected H/M/L {m['expected_hml']}, got {stats['hml']}")
        if stats["formulas"] != m["expected_formulas"]:
            failures.append(f"{m['name']}: expected {m['expected_formulas']} formulas, got {stats['formulas']}")
        if not stats["has_11a_to_11d"]:
            failures.append(f"{m['name']}: missing 11a-11d Limitation of Liability split")
        if stats["fit_to_width"] != m["expected_fit_to_width"]:
            failures.append(
                f"{m['name']}: expected FitToWidth={m['expected_fit_to_width']}, got {stats['fit_to_width']}"
            )
        if m["expected_row1_substr"].lower() not in stats["row1_topic"].lower():
            failures.append(
                f"{m['name']}: Row 1 signature mismatch — expected {m['expected_row1_substr']!r}, got {stats['row1_topic']!r}"
            )

    print("\n--- Transcript Word Counts (Full File, Including Prompts/Headers) ---")
    for m in MODELS:
        md_path = REPO_ROOT / m["dir"] / "transcript_turns_1_to_4.md"
        if not md_path.exists():
            failures.append(f"Missing transcript markdown: {md_path}")
            continue
        wc = count_words(md_path)
        if wc < 1000:
            failures.append(f"{m['name']}: transcript unexpectedly short ({wc} words)")
        print(f"  {m['name']:<24} {md_path.relative_to(REPO_ROOT)} -> {wc:,} words")

    print("\n" + "=" * 92)
    if failures:
        print("VERIFICATION FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print("ALL DETERMINISTIC CHECKS PASSED (exit code 0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
