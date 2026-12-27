"""Offline B2 review inventory. No user data or approval decisions."""
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / "staging/independent"
OUT = ROOT / "docs/pilot"
FILES = {
    "index.html": "Core prompts and answers, feedback, hints, Lessons, Stories, Reference, speech cues, analytics and navigation",
    "real-life.js": "Ten supplemental exchanges and alternatives, register notes and cues",
    "conversation/index.html": "Talk prompts and setup",
    "conversation/conversation.css": "Talk styling",
    "conversation/discovery.js": "Prototype discovery link and text",
    "conversation/ui.mjs": "Dialogue coaching and interface",
    "conversation/meeting.mjs": "Four scenarios, dynamic name and cafe replies",
    "conversation/responses.mjs": "Alternative responses",
    "conversation/pronunciation.mjs": "Pronunciation cues and speech",
    "badges/greek-heritage.webp": "Badge illustrations",
    "stories/saint-basil.webp": "Story art",
    **{f"characters/hermes/hermes-{pose}.webp": "Hermes character art"
       for pose in ("neutral", "welcoming", "attentive", "thoughtful", "celebrating")},
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def table(rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerows(rows)
    return out.getvalue().encode()


def inventory():
    files = [["relative_path", "sha256", "review_scope"]]
    for path, scope in sorted(FILES.items()):
        files.append([path, digest((STAGE / path).read_bytes()), scope])
    html = (STAGE / "index.html").read_text(encoding="utf-8")
    seed, _ = json.JSONDecoder().raw_decode(html.split("const seed=", 1)[1])
    with (ROOT / "docs/INDEPENDENT_CONTENT_PROVENANCE.csv").open(encoding="utf-8-sig") as f:
        source = list(csv.DictReader(f))
    records = {r["question_id"]: r for r in source}
    if len(records) != len(source) or len(seed) != len(records) or set(records) != {q["id"] for q in seed}:
        raise ValueError("Resolve missing or duplicate exercise IDs before review")
    items = [["question_id", "topic", "answers", "item_sha256", "inventory_rights", "inventory_language"]]
    for q in seed:
        r = records[q["id"]]
        if q["topic"] != r["topic"] or len(q["answers"]) != int(r["current_accepted_answer_count"]):
            raise ValueError("Reconcile provenance for " + q["id"])
        data = json.dumps(q, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        items.append([q["id"], q["topic"], len(q["answers"]), digest(data), r["review_status"], r["linguistic_status"]])
    return {"bundle.csv": table(files), "exercises.csv": table(items)}


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write"]):
        sys.exit("Usage: python tests/pilot_inventory.py [--write]")
    for name, data in inventory().items():
        if "--write" in sys.argv:
            (OUT / name).write_bytes(data)
        elif (OUT / name).read_bytes() != data:
            sys.exit(f"{name} changed. Review the differences before revising the snapshot.")
        print(name, digest(data))
    print("Review inventory only. No pilot permission inferred.")
