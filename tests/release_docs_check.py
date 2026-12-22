"""Check release documentation authority without treating a candidate as deployed."""
from pathlib import Path
import argparse
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = r"v\d+\.\d+\.\d+(?:-[\w.]+)?"

def check(readme, index, register, html, root_changed=False):
    errors = []
    link = "docs/RELEASE_STATUS.md"
    if not re.search(r"\[[^\]]+\]\(" + re.escape(link) + r"\)", readme):
        errors.append("README must link to docs/RELEASE_STATUS.md")
    if re.search(r"^##\s+Current release\s*$", readme, re.M | re.I):
        errors.append("README must not duplicate the current release section")
    if re.search(VERSION, readme):
        errors.append("README must not maintain application version literals; use the release register")
    if not re.search(r"\[[^\]]+\]\(RELEASE_STATUS\.md\)", index):
        errors.append("Documentation index must link to RELEASE_STATUS.md")
    # This row is the authoritative deployed version, not a dated historical entry.
    rows = re.findall(r"^\|\s*\[Production\]\([^\n]+?\)\s*\|\s*(" + VERSION + r")\b", register, re.M)
    footer = re.findall(r'<span class="release-version">\s*(' + VERSION + r')\b', html)
    if len(rows) != 1:
        errors.append("Release register must have exactly one current Production environment row")
    if len(footer) != 1:
        errors.append("Production root must have exactly one release-version footer")
    if len(rows) == len(footer) == 1 and rows[0] != footer[0] and not root_changed:
        errors.append(f"Production root {footer[0]} and register {rows[0]} disagree; reconcile the verified deployment")
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="")
    args = parser.parse_args()
    root_changed = False
    if args.base and not re.fullmatch(r"0+", args.base):
        result = subprocess.run(
            ["git", "diff", "--quiet", args.base, "HEAD", "--", "index.html"],
            cwd=ROOT, check=False)
        if result.returncode not in (0, 1):
            raise SystemExit("Cannot compare the candidate root with its base")
        root_changed = result.returncode == 1
    files = ["README.md", "docs/README.md", "docs/RELEASE_STATUS.md", "index.html"]
    errors = check(*( (ROOT / name).read_text(encoding="utf-8") for name in files), root_changed=root_changed)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if root_changed:
        print("Production candidate differs from base; deployed-version equality rechecked on next documentation-only change.")
    print("Release documentation integrity passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
