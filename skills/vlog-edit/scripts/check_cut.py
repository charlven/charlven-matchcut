"""Check a contiguous picture track and optionally an insert/extend-only revision."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path, PureWindowsPath
from typing import NamedTuple


class Shot(NamedTuple):
    source: str
    kind: str
    rate: Fraction
    at: Fraction
    end: Fraction
    frames: int
    start: int


def source_path(name, key, root):
    if (not isinstance(name, str) or not name.strip() or PureWindowsPath(name).anchor
            or '\\' in name or '\x00' in name):
        raise ValueError(f"{key}: expected a relative path using /")
    path = Path(name)
    if ".." in path.parts or not path.name:
        raise ValueError(f"{key}: expected a relative source")
    if root is not None:
        resolved = (root / path).resolve()
        if not resolved.is_relative_to(root) or not resolved.is_file():
            raise ValueError(f"{key}: missing source or outside root")
    return path.as_posix()


def unique_fields(pairs):
    obj = {}
    for name, value in pairs:
        if name in obj:
            raise ValueError(f"duplicate JSON field {name!r}")
        obj[name] = value
    return obj


def rational(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValueError("expected a number or fraction")
    return Fraction(str(value))


def read_cut(path, root=None):
    data = json.loads(path.read_text(encoding="utf-8-sig"), parse_float=str, object_pairs_hook=unique_fields)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    fps = rational(data["fps"])
    if fps <= 0 or not isinstance(data["shots"], list) or not data["shots"]:
        raise ValueError("expected positive fps and a non-empty shot list")
    shots = {}
    cursor = 0
    for row in data["shots"]:
        if not isinstance(row, dict):
            raise ValueError("expected a shot object")
        key, src = row["id"], row["source"]
        if not isinstance(key, str) or not key.strip() or key in shots:
            raise ValueError(f"missing or duplicate id {key!r}")
        src = source_path(src, key, root)
        start, frames = row["start"], row["frames"]
        if type(start) is not int or start != cursor:
            raise ValueError(f"{key}: expected program start {cursor}, got {start}")
        if type(frames) is not int or frames <= 0:
            raise ValueError(f"{key}: invalid frame count")
        at = rational(row["in_seconds"])
        rate = rational(row.get("rate", 1))
        kind = row.get("kind", "video")
        if at < 0 or rate <= 0 or kind not in ("video", "still", "freeze"):
            raise ValueError(f"{key}: invalid source time, rate or kind")
        if kind != "video" and rate != 1:
            raise ValueError(f"{key}: holds have no playback rate")
        end = at + frames * rate / fps if kind == "video" else at
        shots[key] = Shot(src, kind, rate, at, end, frames, start)
        cursor += frames
    return fps, cursor, shots


def check_revision(old, new):
    if new[0] != old[0]:
        raise ValueError("frame rate changed")
    before, after = old[2], new[2]
    missing = before.keys() - after.keys()
    if missing:
        raise ValueError(f"lost shots {sorted(missing)}")
    if [i for i in after if i in before] != list(before):
        raise ValueError("existing shots reordered")
    for key, a in before.items():
        b = after[key]
        if (a.source != b.source or a.kind != b.kind or a.rate != b.rate
                or b.at > a.at or b.end < a.end or b.frames < a.frames):
            raise ValueError(f"{key}: source, kind, speed or coverage changed")
    added = [k for k in after if k not in before]
    extended = [k for k in before if after[k].frames > before[k].frames]
    return added, extended


def coverage(cut, source, start, end):
    """Intersect half-open source intervals. Repeated material counts once."""
    fps, _, shots = cut
    hits = []
    spans = []
    for key, shot in shots.items():
        if shot.source != source or shot.kind != "video":
            continue
        left, right = max(start, shot.at), min(end, shot.end)
        if left >= right:
            continue
        spans.append((left, right))
        origin = shot.start / fps
        hits.append(dict(shot_id=key, source_seconds=[str(left), str(right)],
                         program_seconds=[str(origin + (t - shot.at) / shot.rate)
                                          for t in (left, right)]))
    cursor = start
    gaps = []
    for left, right in sorted(spans):
        if left > cursor:
            gaps.append([str(cursor), str(left)])
        cursor = max(cursor, right)
    if cursor < end:
        gaps.append([str(cursor), str(end)])
    status = "absent" if not hits else ("partial" if gaps else "full")
    return dict(status=status, missing_source_seconds=gaps, uses=hits)


def compare_selects(cut, path, root=None):
    results = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        headers = rows.fieldnames or []
        if (not {"shot_id", "source", "in_seconds", "out_seconds"}.issubset(headers)
                or len(set(headers)) != len(headers)):
            raise ValueError("missing or duplicate selects columns")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"Row {rows.line_num}: unexpected number of fields")
            key = row["shot_id"].strip()
            if not key or key in results:
                raise ValueError(f"Row {rows.line_num}: missing or duplicate shot_id")
            src = source_path(row["source"], key, root)
            start, end = Decimal(row["in_seconds"]), Decimal(row["out_seconds"])
            if not (start.is_finite() and end.is_finite() and 0 <= start < end):
                raise ValueError(f"{key}: invalid source interval")
            results[key] = coverage(cut, src, Fraction(start), Fraction(end))
    if not results:
        raise ValueError("Empty selects list")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cut", type=Path)
    parser.add_argument("--append-only", type=Path, metavar="BASELINE")
    parser.add_argument("--media-root", type=Path)
    parser.add_argument("--selects", type=Path, metavar="CSV",
                        help="report coverage of source intervals across all moving shots")
    args = parser.parse_args()
    try:
        root = args.media_root.resolve() if args.media_root else None
        result = read_cut(args.cut, root)
        fps, frames, shots = result
        report = dict(shots=len(shots), frames=frames, seconds=str(frames / fps),
                      media_paths_checked=root is not None)
        if args.append_only:
            old = read_cut(args.append_only, root)
            added, extended = check_revision(old, result)
            report.update(added=added, extended=extended, delta_seconds=str((frames-old[1])/fps))
        if args.selects:
            report["selects"] = compare_selects(result, args.selects, root)
        print(json.dumps(report, ensure_ascii=False))
    except (ValueError, KeyError, OSError, ZeroDivisionError, RuntimeError, InvalidOperation, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
