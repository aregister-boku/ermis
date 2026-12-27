"""Check a private, offline access-test matrix. No network or participant data."""
import csv
import hashlib
import itertools
import sys
from pathlib import Path

BUNDLE = Path(__file__).resolve().parents[1] / "docs/pilot/bundle.csv"
COLUMNS = ["bundle_sha256", "origin_role", "resource", "session", "observed", "evidence_ref"]
SESSIONS = ("admitted", "signed_out", "unrelated", "revoked")
ROLES = ("class", "alternate")


def matrix():
    digest = hashlib.sha256(BUNDLE.read_bytes()).hexdigest()
    with BUNDLE.open(encoding="utf-8") as f:
        paths = [row["relative_path"] for row in csv.DictReader(f)]
    for role, path, session in itertools.product(ROLES, ["/", "conversation/", *paths], SESSIONS):
        yield (digest, role, path, session)


def check(rows):
    remaining = set(matrix())
    errors = []
    for n, row in enumerate(rows, 2):
        if len(row) != len(COLUMNS) or tuple(row[:4]) not in remaining:
            errors.append(f"Row {n} is malformed, duplicated or for another bundle")
            continue
        remaining.remove(tuple(row[:4]))
        _, role, _, session, result, evidence = row
        expected = "matched" if (role, session) == ("class", "admitted") else "denied"
        if result != expected or not evidence.strip():
            errors.append(f"Row {n} needs {expected} and a private evidence reference")
    if remaining:
        errors.append(f"{len(remaining)} missing checks")
    return errors


if __name__ == "__main__":
    if sys.argv[1:] == ["--template"]:
        writer = csv.writer(sys.stdout)
        writer.writerow(COLUMNS)
        writer.writerows((*key, "", "") for key in matrix())
    elif not sys.argv[1:]:
        reader = csv.reader(sys.stdin)
        if next(reader, []) != COLUMNS:
            sys.exit("Expected a completed private CSV on standard input")
        problems = check(reader)
        if problems:
            sys.exit("\n".join(problems[:6]) + f"\nAccess blocked ({len(problems)} issues)")
        print("Reported observations match the matrix. Verify evidence independently. Pilot remains closed.")
    else:
        sys.exit("Use --template or pass a completed CSV on standard input.")
