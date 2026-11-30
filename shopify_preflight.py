#!/usr/bin/env python3
"""Local-first checks for common Shopify-style product CSV problems."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def inspect_csv(path: Path) -> dict:
    """Read a CSV and return headers, padded rows, and advisory findings."""
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, strict=True)
            records = list(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        raise ValueError(f"Could not read CSV: {exc}") from exc

    if not records or not any(cell.strip() for row in records for cell in row):
        raise ValueError("The CSV is empty.")

    headers = records[0]
    data_rows = records[1:]
    width = max([len(headers), *(len(row) for row in data_rows)], default=len(headers))
    output_headers = list(headers)
    for index in range(len(headers), width):
        output_headers.append(f"Extra Column {index - len(headers) + 1}")

    findings: list[dict] = []

    def add(row: int, field: str, severity: str, message: str) -> None:
        findings.append({
            "row": row,
            "field": field,
            "severity": severity,
            "message": message,
        })

    # Keep duplicate header columns intact, but flag them because they make
    # column mapping ambiguous and can cause downstream tools to misread data.
    normalized = [header.strip().casefold() for header in headers]
    seen_headers: dict[str, int] = {}
    for column_number, header in enumerate(normalized, start=1):
        if header and header in seen_headers:
            add(
                1,
                "Duplicate header",
                "warning",
                f"Header {headers[column_number - 1]!r} duplicates column "
                f"{seen_headers[header]} after trimming spaces and ignoring case.",
            )
        elif header:
            seen_headers[header] = column_number

    def first_column(*names: str) -> int | None:
        for name in names:
            if name in headers:
                return headers.index(name)
        return None

    handle_col = first_column("Handle", "URL handle")
    title_col = first_column("Title")
    sku_col = first_column("Variant SKU")

    if handle_col is None:
        add(
            1,
            "Handle",
            "warning",
            "No Handle or URL handle column. A handle is needed for product updates and variant products.",
        )
    if title_col is None:
        add(1, "Title", "error", "Missing required Title column with exact Shopify header capitalization.")

    seen_skus: dict[str, int] = {}
    padded_rows: list[list[str]] = []

    for line_number, original in enumerate(data_rows, start=2):
        row = list(original)
        if len(row) != len(headers):
            add(
                line_number,
                "Row width",
                "warning",
                f"Expected {len(headers)} fields but found {len(row)}.",
            )
        if len(row) < width:
            row.extend([""] * (width - len(row)))
        padded_rows.append(row)

        if handle_col is not None:
            value = row[handle_col].strip() if handle_col < len(row) else ""
            if not value:
                add(line_number, "Handle", "error", "Handle is blank.")

        if title_col is not None:
            value = row[title_col].strip() if title_col < len(row) else ""
            if not value:
                add(line_number, "Title", "warning", "Title is blank.")

        if sku_col is not None and sku_col < len(row):
            value = row[sku_col].strip()
            if value:
                if value in seen_skus:
                    add(
                        line_number,
                        "Variant SKU",
                        "warning",
                        f"Duplicate SKU also appears on row {seen_skus[value]}.",
                    )
                else:
                    seen_skus[value] = line_number

    return {
        "headers": output_headers,
        "rows": padded_rows,
        "findings": findings,
        "data_row_count": len(data_rows),
    }


def write_csv(path: Path, headers: list[str], rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a Shopify-style product CSV and export an advisory report."
    )
    parser.add_argument("input", type=Path, help="Path to source CSV")
    parser.add_argument("--output", type=Path, help="Path for padded CSV output")
    parser.add_argument("--report", type=Path, help="Path for JSON findings report")
    args = parser.parse_args(argv)

    try:
        result = inspect_csv(args.input)
        if args.output:
            write_csv(args.output, result["headers"], result["rows"])
        if args.report:
            report = {
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "tool": "Shopify CSV Preflight",
                "prototype": True,
                "data_rows": result["data_row_count"],
                "issue_count": len(result["findings"]),
                "findings": result["findings"],
            }
            args.report.write_text(
                json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2

    errors = sum(item["severity"] == "error" for item in result["findings"])
    warnings = len(result["findings"]) - errors
    print(
        f"Checked {result['data_row_count']} data rows: "
        f"{errors} error(s), {warnings} warning(s)."
    )
    if args.output:
        print(f"CSV output: {args.output}")
    if args.report:
        print(f"JSON report: {args.report}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
