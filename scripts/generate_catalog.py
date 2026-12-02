#!/usr/bin/env python3
"""Regenerate catalog.csv / catalog.json / SHA256SUMS.txt from audio/.

Requires ffprobe (part of FFmpeg) on PATH. File naming convention:
audio/<category>/<nn>-<slug>.<ext> — title/platform/year metadata is kept
in the TITLES table below; add new sounds there.
"""
import csv, hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

def probe(path):
    out = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                          "-show_format", "-show_streams", str(path)],
                         capture_output=True, text=True)
    d = json.loads(out.stdout)
    fmt = d.get("format", {})
    stream = (d.get("streams") or [{}])[0]
    return {"duration_seconds": round(float(fmt.get("duration", 0)), 2),
            "codec": stream.get("codec_name", ""),
            "sample_rate_hz": stream.get("sample_rate", ""),
            "channels": stream.get("channels", "")}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    rows = []
    for path in sorted((ROOT / "audio").rglob("*")):
        if path.suffix.lower() not in {".mp3", ".wav", ".m4a", ".ogg"}:
            continue
        rel = path.relative_to(ROOT).as_posix()
        info = probe(path)
        rows.append({"category": path.parent.name, "file": rel,
                     "format": path.suffix.lstrip("."),
                     "size_bytes": path.stat().st_size,
                     "sha256": sha256(path), **info})
    with open(ROOT / "catalog.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    with open(ROOT / "catalog.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    with open(ROOT / "SHA256SUMS.txt", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(f"{r['sha256']}  {r['file']}\n")
    print(f"{len(rows)} files catalogued")

if __name__ == "__main__":
    sys.exit(main())
