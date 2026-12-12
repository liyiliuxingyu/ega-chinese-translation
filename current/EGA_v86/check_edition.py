"""Validate edition 86 source numbering, inherited text, and PDF output."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

import fitz
import build

HERE = Path(__file__).resolve().parent
ED = 86
SEC = 21
KEYWORD = "除子"
BODY = "section21-backmatter-a-body.tex"


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def read(name):
    return json.loads((HERE / name).read_text())


def verify():
    stem = f"section{SEC}"
    body = (HERE / BODY).read_text()
    fac = read("source-numbering.json")
    marks = re.findall(r"\\(egas|egap|egapar|tag)\{(" + str(SEC) + r"\.[\d.]+)\}", body)
    ids = [n for macro, n in marks]
    main = [n for macro, n in marks if n.count(".") == 2 and macro != "tag"]
    embedded = [n for macro, n in marks if n.count(".") > 2 and macro != "tag"]
    tags = [n for macro, n in marks if macro == "tag"]
    assert main == fac["main_entries"], main
    assert Counter(embedded) == Counter(fac["embedded"]), (embedded, fac["embedded"])
    assert Counter(tags) == Counter(fac["tags"]), (tags, fac["tags"])
    assert len(re.findall(r"\\(?:origfootnote\{|footnote\{原注)", body)) == len(fac["footnotes"])
    assert body.count(r"\transnote{") == len(fac.get("translator_notes", []))

    before = [sha(HERE / n) for n in [stem + ".tex", "single.tex"]]
    build.generate()
    assert before == [sha(HERE / n) for n in [stem + ".tex", "single.tex"]]

    base = build.PREVIOUS.read_text()
    original, _, old_tail = build.block(build.block(base, "frontmatter.tex")[2], "remaining-v85.tex")
    full = (HERE / "single.tex").read_text()
    inherited, new_body, end = build.block(build.block(full, "frontmatter.tex")[2], BODY)
    gap, _, new_tail = build.block(end, "remaining-v86.tex")
    assert original == inherited and old_tail == new_tail and not gap
    assert new_body.count(body.strip()) == 1

    section_expected = build.updated_section_base()
    section_body = r"\renewcommand{\newscope}{IV-21}" + "\n" + body.strip() + "\n"
    section_full = (HERE / "section21.tex").read_text()
    assert section_full.count(section_body) == 1
    assert section_full.replace(section_body, "") == section_expected

    outputs = {}
    pat = r"(?<![\d.])" + str(SEC) + r"\.\d+\.\d+(?:\.\d+)?(?![\d.])"
    for name, tex in [(stem, stem), ("main", "single")]:
        with fitz.open(HERE / (name + ".pdf")) as doc:
            toc = doc.get_toc()
            ix = next(j for j, (_, t, _) in enumerate(toc) if t.startswith(f"§{SEC} ") and KEYWORD in t)
            begin = toc[ix][2]
            stop = next((p - 1 for _, t, p in toc[ix + 1:] if t == "第四章的接续位置"), len(doc))
            found = Counter()
            for page in doc.pages(begin - 1, stop):
                txt = "".join(page.get_text().split())
                found.update(re.findall(pat, txt))
                for x, y, r, b, *_ in page.get_text("blocks"):
                    assert -1 <= x <= r <= page.rect.width + 1 and -1 <= y <= b <= page.rect.height + 1, (name, page.number + 1)
            assert not (Counter(ids) - found), (name, Counter(ids) - found)
            starts = [(int(m.group(1)), p) for _, t, p in toc[ix + 1:] if begin <= p <= stop and (m := re.match(r"^" + str(SEC) + r"\.(\d+)\s", t))]
            assert [i for i, p in starts] == fac["toc_subsections"], starts
            outputs[name] = {
                "pages": len(doc),
                "section_physical_pages": [begin, stop],
                "subsection_start_pages": [p for i, p in starts],
                "tex_sha256": sha(HERE / (tex + ".tex")),
                "pdf_sha256": sha(HERE / (name + ".pdf")),
            }
    return ids, outputs


if __name__ == "__main__":
    ids, outputs = verify()
    check = read("CHECKS.json")
    assert ids == check["numbered_positions"]
    for name, row in outputs.items():
        for field in ("pages", "section_physical_pages", "subsection_start_pages", "tex_sha256"):
            assert row[field] == check["outputs"][name][field]
    print("Validated source numbering, regenerated inputs, inherited text, page bounds, PDF contents and bookmarks.")
