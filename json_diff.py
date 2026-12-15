#!/usr/bin/env python3
"""Compare two JSON files and report added, removed, and changed paths.

Stdlib only. Exit codes: 0 = identical, 1 = differences found, 2 = error.
"""
import json
import sys


def fmt(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def diff(old, new, path="$", out=None):
    if out is None:
        out = []
    if type(old) is not type(new):
        # bool is a subclass of int in Python; treat True vs 1 as a change.
        out.append(f"changed {path}: {fmt(old)} -> {fmt(new)}")
        return out
    if isinstance(old, dict):
        for key in sorted(old.keys() - new.keys()):
            out.append(f"removed {path}.{key}: {fmt(old[key])}")
        for key in sorted(new.keys() - old.keys()):
            out.append(f"added {path}.{key}: {fmt(new[key])}")
        for key in sorted(old.keys() & new.keys()):
            diff(old[key], new[key], f"{path}.{key}", out)
    elif isinstance(old, list):
        shared = min(len(old), len(new))
        for i in range(shared):
            diff(old[i], new[i], f"{path}[{i}]", out)
        for i in range(shared, len(old)):
            out.append(f"removed {path}[{i}]: {fmt(old[i])}")
        for i in range(shared, len(new)):
            out.append(f"added {path}[{i}]: {fmt(new[i])}")
    elif old != new:
        out.append(f"changed {path}: {fmt(old)} -> {fmt(new)}")
    return out


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main(argv):
    if len(argv) != 3:
        print("usage: json_diff.py OLD.json NEW.json", file=sys.stderr)
        return 2
    try:
        old = load(argv[1])
        new = load(argv[2])
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    lines = diff(old, new)
    for line in lines:
        print(line)
    print(f"{len(lines)} difference(s)")
    return 1 if lines else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
