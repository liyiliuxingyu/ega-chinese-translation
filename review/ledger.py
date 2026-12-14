"""Build the conservative per-witness page register. Python 3.9+, no network."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = HERE.parent / "current" / "EGA_v90" / "CORPUS.json"
FIELDS = ("source", "reader_page", "printed_page", "translation", "review",
          "math", "evidence", "note")
FIRST = "EGAI.pdf"
LAST = "EGAIV.4.pdf"

def render(manifest, events):
    sources = manifest["sources"]
    rows = {}
    for source in sources:
        name = Path(source["path"]).name
        for n in range(1, source["reader_pages"] + 1):
            key = (name, n)
            assert key not in rows, key
            rows[key] = [name, n, "", "待核", "未验证", "未验证", "", ""]
    assert len(rows) == manifest["reader_pages"] == 2174 and len(sources) == 13
    for edition, start, end in [(91,11,20), (92,21,22), (93,23,35), (94,35,54),
                                (95,54,60), (96,60,69), (97,69,79)]:
        for p in range(start, end + 1):
            row = rows[FIRST, p - 1]
            row[2:5] = [p, "旧版有译稿", "旧版有回校记录"]
            row[6] = (row[6] + " " + f"v{edition}/SOURCE_MAP.md").strip()
    for edition,start,end in [(98,80,97),(99,97,104)]:
        for p in range(start,end+1):
            row=rows[FIRST,p-1]
            row[2:5]=[p, "旧版有译稿", "旧版有回校记录"]
            row[6]=(row[6]+" "+f"v{edition}-SOURCE_MAP.md").strip()
    for p in (301,302):
        rows[LAST, p - 1][2:] = [p, "旧版有译稿", "旧版部分回校", "未验证",
                                 "v97/SOURCE_MAP.md", "21.10.18–19"]
    for p in (40,41,55):
        rows["EGA5_francais.pdf",p][6:] = ["v97/PENDING_ISSUES.md", "存缺文，待异本对读"]
    seen = set()
    for entry in events:
        key = entry["source"], entry["reader_page"]
        if key not in rows or key in seen:
            raise ValueError(key)
        seen.add(key)
        for i, field in enumerate(FIELDS[2:], 2):
            value = str(entry[field])
            if not value.strip() or value[0] in "=+-@" or "\n" in value:
                raise ValueError((key, field))
            rows[key][i] = value
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows(rows.values())
    return out.getvalue().encode("utf-8")

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--write", action="store_true")
    args = cli.parse_args()
    raw = render(json.loads(MANIFEST.read_text("utf-8")),
                 json.loads((HERE/"events.json").read_text("utf-8")))
    target = HERE/"pages.csv"
    if args.write:
        target.write_bytes(raw)
    if raw != target.read_text("utf-8").encode():
        raise SystemExit("pages.csv differs from the evidence register")
    print(len(raw.decode().splitlines()) - 1, "rows", hashlib.sha256(raw).hexdigest())
