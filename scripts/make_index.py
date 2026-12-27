#!/usr/bin/env python3
"""Write DECLARATION_INDEX.csv (module, declaration, source sha256) and SOURCE_SHA256.json."""
import csv, hashlib, json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
rows, hashes = [], {}
pat = re.compile(r"^(?:noncomputable\s+)?(?:theorem|lemma|def)\s+([A-Za-z0-9_'.]+)", re.M)
for f in sorted((root / "CollatzCritical").glob("*.lean")) + [root / "CollatzCritical.lean", root / "CollatzCriticalTests.lean", root / "Audit.lean"]:
    src = f.read_text(encoding="utf-8"); h = hashlib.sha256(src.encode()).hexdigest()
    hashes[str(f.relative_to(root))] = h
    ns = re.search(r"^namespace\s+(\S+)", src, re.M)
    for name in pat.findall(src):
        rows.append((f.stem, f"{ns.group(1)}.{name}" if ns else name, h))
with open(root / "DECLARATION_INDEX.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["module", "named_declaration", "source_sha256"]); w.writerows(rows)
(root / "SOURCE_SHA256.json").write_text(json.dumps(hashes, indent=2) + "\n")
print(f"DECLARATION_INDEX.csv: {len(rows)} declarations; SOURCE_SHA256.json: {len(hashes)} files")
