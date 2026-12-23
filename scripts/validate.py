#!/usr/bin/env python3
"""Validate CSV dialect metadata and public fixtures."""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path


def validate_dialect(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != 1:
        raise ValueError("dialect schema must be 1")
    for key in ("delimiter", "quotechar"):
        if not isinstance(data.get(key), str) or len(data[key]) != 1:
            raise ValueError(f"dialect {key} must be one character")
    if data.get("encoding") != "utf-8":
        raise ValueError("dialect encoding must be utf-8")
    if not isinstance(data.get("header"), bool):
        raise ValueError("dialect header must be boolean")


def validate_samples(root: Path, dialect: dict) -> int:
    samples = sorted((root / "samples").glob("*.csv"))
    if not samples:
        raise ValueError("no CSV fixtures found")
    delimiter = dialect["delimiter"]
    quotechar = dialect["quotechar"]
    for sample in samples:
        raw = sample.read_bytes()
        if b"\x00" in raw:
            raise ValueError(f"{sample.name}: NUL byte not allowed")
        text = raw.decode("utf-8-sig")
        rows = list(csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, quotechar=quotechar))
        if not rows or not rows[0]:
            raise ValueError(f"{sample.name}: missing header")
        width = len(rows[0])
        for index, row in enumerate(rows[1:], start=2):
            if len(row) != width:
                raise ValueError(f"{sample.name}:{index}: expected {width} fields, got {len(row)}")
    return len(samples)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    try:
        validate_dialect(root / "schema" / "dialect.json")
        dialect = json.loads((root / "schema" / "dialect.json").read_text(encoding="utf-8"))
        count = validate_samples(root, dialect)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"csv validation failed: {exc}", file=sys.stderr)
        return 1
    print(f"csv validation ok ({count} fixtures)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
