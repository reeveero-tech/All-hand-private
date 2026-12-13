"""Integrity check for the evidence tree: every JSON parses, and every scans/**/manifest.json lists files whose
SHA-256 (of the decompressed bytes for *.gz) matches. Deterministic, offline. Exit 1 on any mismatch."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bad = []
for p in root.rglob("*.json"):
    if ".git" in p.parts:
        continue
    try:
        json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        bad.append(f"{p}: invalid JSON: {e}")
for m in root.glob("scans/**/manifest.json"):
    man = json.loads(m.read_text(encoding="utf-8"))
    for name, digest in (man.get("files") or {}).items():
        f = m.parent / name
        if not f.exists():
            bad.append(f"{m}: missing {name}")
            continue
        data = gzip.decompress(f.read_bytes()) if f.suffix == ".gz" else f.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            bad.append(f"{m}: sha256 mismatch for {name}")
print("\n".join(bad) or "evidence tree OK")
sys.exit(1 if bad else 0)
