"""Verify the edition against the independent number inventory and the regenerated sources."""
import hashlib
import json
import re
from pathlib import Path

import fitz
import build

HERE = Path(__file__).resolve().parent
MAX_ITEMS = (6, 6, 9, 10, 8, 4, 11, 3, 6, 4, 5, 8, 12, 3, 15, 6)
DUPLICATED = "17.13.9.1"
PATTERN = r"(?<![\d.])17\.\d+\.\d+(?:\.\d+)?(?![\d.])"


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def verify():
    body = (HERE / "section17-body.tex").read_text()
    ids = re.findall(r"\\(?:egas|egap|tag)\{(17\.[\d.]+)\}", body)
    main_ids = [n for n in ids if n.count(".") == 2]
    assert main_ids == [f"17.{sub}.{item}" for sub, count in enumerate(MAX_ITEMS, 1) for item in range(1, count+1)]
    assert len(ids) == 152 and len(set(ids)) == 151 and ids.count(DUPLICATED) == 2
    assert body.count(r"\origfootnote{") + body.count(r"\footnote{原注。") == 3
    named = ["section17.tex","single.tex"]
    old = [sha(HERE / n) for n in named]
    build.generate()
    assert [sha(HERE / n) for n in named] == old
    full = (HERE / "single.tex").read_text()
    base = (HERE.parent / "EGA_v44/single.tex").read_text()
    prefix_old, _, tail_old = build.block(build.block(base,"frontmatter.tex")[2],"remaining-v44.tex")
    prefix_new, insertion, rest = build.block(build.block(full,"frontmatter.tex")[2],"section17-body.tex")
    gap, _, tail_new = build.block(rest,"remaining-v45.tex")
    assert prefix_old == prefix_new and tail_old == tail_new and not gap
    assert insertion.count(body.strip()) == 1
    outputs = {}
    for pdf, tex in [("section17","section17"),("main","single")]:
        with fitz.open(HERE / (pdf+".pdf")) as doc:
            toc = doc.get_toc()
            ix = next(j for j, (_, t, _) in enumerate(toc) if t.startswith("§17 ") and "非分歧" in t)
            begin = toc[ix][2]
            stop = next((p-1 for _,t,p in toc[ix+1:] if t == "第四章的接续位置"),len(doc))
            printed = []
            for page in doc.pages(begin-1,stop):
                printed.append("".join(page.get_text().split()))
                for x,y,r,b,*_ in page.get_text("blocks"):
                    assert -1 <= x <= r <= page.rect.width+1 and -1 <= y <= b <= page.rect.height+1, (pdf,page.number+1)
            found=re.findall(PATTERN,"".join(printed))
            assert not (set(ids)-set(found)) and found.count(DUPLICATED)>=2
            marks=[(m.group(1),p) for _,t,p in toc[ix+1:] if begin<=p<=stop and (m:=re.match(r"^17\.(\d+)\s",t))]
            assert [int(k) for k,p in marks] == list(range(1,17)), marks
            outputs[pdf]={"pages":len(doc),"section_physical_pages":[begin,stop],"subsection_start_pages":[p for k,p in marks],
                          "tex_sha256":sha(HERE/(tex+".tex")),"pdf_sha256":sha(HERE/(pdf+".pdf"))}
    return ids, outputs


if __name__ == "__main__":
    ids, outputs = verify()
    checks=json.loads((HERE/"CHECKS.json").read_text())
    assert checks["numbered_positions"] == ids
    for name,row in outputs.items():
        for field in ("pages","section_physical_pages","subsection_start_pages","tex_sha256"):
            assert checks["outputs"][name][field] == row[field]
    print("Verified predecessor preservation, self-contained TeX, both PDFs, 116 main entries and 36 further numbered positions.")
