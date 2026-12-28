"""ERM-004 privacy inventory. Scan tracked files and reachable Git history.
Report paths and categories only, never learner record values.
This is a structured-data audit, not proof that arbitrary free text is anonymous.
"""
import csv
import io
import json
import re
import subprocess
import zipfile
from pathlib import PurePosixPath
from xml.etree import ElementTree as ET

def git(*args):
    return subprocess.check_output(["git",*args])

def candidates(obj):
    if isinstance(obj,dict):
        if any(k in obj for k in ("events","sessions","activePractice")) and any(k in obj for k in ("bank","cycleStart","weights")):
            yield "learner-state/backup schema"
        if {"item","answer","grade","session"}<=obj.keys():
            yield "learner event"
        if isinstance(obj.get("privateNote"),str) and obj["privateNote"].strip():
            yield "nonempty private note"
        for value in obj.values():yield from candidates(value)
    elif isinstance(obj,list):
        for value in obj:yield from candidates(value)

def classify(path,data):
    ext=PurePosixPath(path).suffix.lower()
    hits=set()
    if ext==".json":
        try:hits.update(candidates(json.loads(data.decode("utf-8-sig"))))
        except (UnicodeError,ValueError):hits.add("unreadable JSON")
    if ext in (".csv",".tsv"):
        try:
            rows=csv.reader(io.StringIO(data.decode("utf-8-sig")),delimiter="\t" if ext==".tsv" else ",")
            header={x.strip().lower() for x in next(rows,[])}
            if {"item","answer","grade","session"}<=header and next(rows,None):
                hits.add("learner event export")
        except (UnicodeError,csv.Error):hits.add("unreadable delimited file")
    if ext in (".docx",".xlsx",".pptx"):
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for name in z.namelist():
                    if not name.endswith(".xml"):continue
                    root=ET.fromstring(z.read(name))
                    # Join XML text for pasted serialized backup/record detection.
                    joined="".join(root.itertext())
                    if re.search(r'"privateNote"\s*:\s*"[^"\s]',joined):
                        hits.add("embedded nonempty private-note field")
                    if re.search(r'"events"\s*:\s*\[\s*\{',joined) and re.search(r'"answer"\s*:',joined) and re.search(r'"grade"\s*:',joined):
                        hits.add("embedded learner event JSON")
        except (zipfile.BadZipFile,ET.ParseError):hits.add("unreadable Office archive")
    if ext not in (".json",".csv",".tsv",".docx",".xlsx",".pptx"):
        # Catch actual serialized learner events in other text formats, not app schema or test fixtures.
        try: obj=json.loads(data.decode("utf-8-sig"));hits.update(candidates(obj))
        except (UnicodeError,ValueError):pass
    if re.search(r"(?:^|/)(?:(?:athena|ermis)-backup[^/]*\.json|athena-events\.csv|[^/]*progress[-_ ]backup[^/]*\.json)$",path,re.I):
        hits.add("suspected personal backup/export filename")
    return hits

def main():
    # Include all refs available in the full clone, and the current PR merge commit.
    commits=git("rev-list","--all","HEAD").decode().splitlines()
    blobs={}
    for commit in commits:
        for entry in git("ls-tree","-r","-z",commit).split(b"\0"):
            if not entry:continue
            meta,path=entry.split(b"\t",1)
            _,kind,sha=meta.decode().split()
            if kind=="blob":blobs.setdefault(sha,set()).add(path.decode("utf-8","replace"))
    tracked=git("ls-files","-z").decode().split("\0")
    print(f"PRIVACY INVENTORY: {len(commits)} commits; {len(blobs)} unique blobs; {len([p for p in tracked if p])} current tracked paths",flush=True)
    # Inventory paths, no blob contents. Flag binary/image material for human content review.
    for p in sorted(set(p for paths in blobs.values() for p in paths)):
        print("PATH "+p,flush=True)
    count=0
    for sha,paths in blobs.items():
        data=git("cat-file","blob",sha)
        for path in sorted(paths):
            hits=classify(path,data)
            if hits:
                count+=1
                print("REVIEW "+path+" "+", ".join(sorted(hits)),flush=True)
    print(f"PRIVACY SUMMARY: {count} structured-data flags; {len(blobs)} unique blobs inspected",flush=True)
    if count:raise SystemExit(1)

if __name__=="__main__":main()
