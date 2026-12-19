"""Validate a UTF-8 selects CSV against an approved media directory."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path, PureWindowsPath


def check_selects(root, path):
    root = root.resolve()
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        headers = rows.fieldnames or []
        required = {"shot_id", "source", "in_seconds", "out_seconds"}
        if not required.issubset(headers):
            raise ValueError("Missing columns: " + ", ".join(sorted(required - set(headers))))
        if len(headers) != len(set(headers)):
            raise ValueError("Duplicate column name")
        for row in rows:
            number = rows.line_num
            if None in row or None in row.values():
                raise ValueError(f"Row {number}: unexpected number of fields")
            shot = row["shot_id"].strip()
            if not shot or shot in seen:
                raise ValueError(f"Row {number}: missing or duplicate shot_id")
            seen.add(shot)
            name = row["source"]
            relative = Path(name)
            if (not name.strip() or PureWindowsPath(name).anchor or "\\" in name
                    or ".." in relative.parts or not relative.name):
                raise ValueError(f"Row {number}: expected a relative path using /")
            source = (root / relative).resolve()
            if not source.is_relative_to(root) or not source.is_file():
                raise ValueError(f"Row {number}: source must be a file inside media_root")
            try:
                start, end = Decimal(row["in_seconds"]), Decimal(row["out_seconds"])
            except InvalidOperation as exc:
                raise ValueError(f"Row {number}: invalid timecode") from exc
            if not (start.is_finite() and end.is_finite() and 0 <= start < end):
                raise ValueError(f"Row {number}: invalid source interval")
    if not seen:
        raise ValueError("Empty selects list")
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="CSV columns: shot_id,source,in_seconds,out_seconds")
    parser.add_argument("media_root", type=Path)
    parser.add_argument("selects", type=Path)
    args = parser.parse_args()
    try:
        print(f"{check_selects(args.media_root, args.selects)} selects checked")
    except (ValueError, OSError, RuntimeError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
