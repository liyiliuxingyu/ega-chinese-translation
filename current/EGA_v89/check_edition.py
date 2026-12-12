"""Validate edition 89 inheritance, original-contents counts, and PDF output."""
import hashlib
import json
from pathlib import Path
import re

import fitz
import build

HERE = Path(__file__).resolve().parent
ED = 89
SEC = 21


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def read(name):
    return json.loads((HERE / name).read_text())


def verify():
    contents = (HERE / build.BODIES[0]).read_text()
    assert contents.count(r"\egatocrow{") == 81
    parts = []
    for page, next_page in [(341, 342), (342, 343), (343, None)]:
        part = contents.split(f"〔底本原印第{page}页〕", 1)[1]
        if next_page is not None:
            part = part.split(f"〔底本原印第{next_page}页〕", 1)[0]
        parts.append(part)
    assert [p.count(r"\egatocrow{") for p in parts] == [27, 31, 23]

    before = [sha(HERE / n) for n in ["section21.tex", "single.tex"]]
    build.generate()
    assert before == [sha(HERE / n) for n in ["section21.tex", "single.tex"]]

    base = build.PREVIOUS.read_text()
    base_articles, _, base_tail = build.block(build.block(base, "frontmatter.tex")[2], "remaining-v88.tex")
    full = (HERE / "single.tex").read_text()
    rest = build.block(full, "frontmatter.tex")[2]
    inherited, contents_body, rest = build.block(rest, build.BODIES[0])
    after, _, new_tail = build.block(rest, "remaining-v89.tex")
    assert inherited == base_articles and base_tail == new_tail and not after.strip()
    assert contents_body.strip() == contents.strip()

    section_base = build.updated_section_base()
    section_insert = r"\renewcommand{\newscope}{IV-21}" + "\n" + build.increments()
    section_full = (HERE / "section21.tex").read_text()
    assert section_full.count(section_insert) == 1
    assert section_full.replace(section_insert, "") == section_base

    outputs = {}
    for name, tex in [("section21", "section21"), ("main", "single")]:
        with fitz.open(HERE / (name + ".pdf")) as doc:
            toc = doc.get_toc()
            ix = next(j for j, (_, t, _) in enumerate(toc) if t.startswith(f"§{SEC} ") and "除子" in t)
            begin = toc[ix][2]
            stop = next((p - 1 for _, t, p in toc[ix + 1:] if t == "第四章的接续位置"), len(doc))
            text = "".join(page.get_text() for page in doc.pages(begin - 1, stop))
            compact = "".join(text.split())
            assert "原目录" in compact and "本目录完整保留原印第341–343页的81个条目" in compact
            assert "主部层" in compact and "Ramanujam" in compact and "Samuel定理" in compact
            for page in doc.pages(begin - 1, stop):
                for x, y, r, b, *_ in page.get_text("blocks"):
                    assert -1 <= x <= r <= page.rect.width + 1
                    assert -1 <= y <= b <= page.rect.height + 1
            starts = [(int(m.group(1)), p) for _, t, p in toc[ix + 1:]
                      if begin <= p <= stop and (m := re.match(r"^" + str(SEC) + r"\.(\d+)\s", t))]
            outputs[name] = {
                "pages": len(doc),
                "section_physical_pages": [begin, stop],
                "subsection_start_pages": [p for _, p in starts],
                "tex_sha256": sha(HERE / (tex + ".tex")),
                "pdf_sha256": sha(HERE / (name + ".pdf")),
            }
    return outputs


if __name__ == "__main__":
    outputs = verify()
    check = read("CHECKS.json")
    for name, row in outputs.items():
        for field in ("pages", "section_physical_pages", "subsection_start_pages", "tex_sha256", "pdf_sha256"):
            assert row[field] == check["outputs"][name][field], (name, field, row[field], check["outputs"][name][field])
    print("Validated inherited text, 81 original-contents entries, page bounds, PDFs and bookmarks.")
