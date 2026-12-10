"""Check the printed numbers and PDF bookmarks against the edition's facsimile inventory."""
import hashlib
import json
import re
from pathlib import Path
import fitz

HERE = Path(__file__).resolve().parent
COMPACT = lambda s: "".join(s.split())
MAXIMA = {13: [7, 12, 9], 14: [6, 7, 14, 10, 12], 15: [4, 4, 4, 3, 10, 10, 11],
          16: [11, 7, 9, 24, 18, 5, 10, 11, 13, 6, 3, 3]}
NUMBER = re.compile(r"(?<![\d.])(?:13|14|15|16)\.\d+\.\d+(?:\.\d+)?(?![\d.])")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_sources():
    import build
    names = ("single.tex", "section13-15.tex", "section16.tex")
    expected = {name: digest(HERE / name) for name in names}
    build.generate()
    assert expected == {name: digest(HERE / name) for name in names}, "source regeneration"
    entries = {}
    for stem, sections in [("section13-15", (13, 14, 15)), ("section16", (16,))]:
        body = (HERE / (stem + "-body.tex")).read_text()
        ids = re.findall(r"\\(?:egas|egap|tag)\{([\d.]+)\}", body)
        main_ids = [i for i in ids if i.count(".") == 2]
        expected = [f"{s}.{i}.{k}" for s in sections
                    for i, n in enumerate(MAXIMA[s], 1) for k in range(1, n + 1)]
        assert main_ids == expected
        assert len(ids) == len(set(ids))
        assert (HERE / (stem + ".tex")).read_text().count(body.strip()) == 1
        assert (HERE / "single.tex").read_text().count(body.strip()) == 1
        entries[stem] = ids
    return entries


def checked_pages(doc, start, stop):
    text = []
    for page in doc.pages(start - 1, stop):
        text.append(COMPACT(page.get_text()))
        for left, top, right, bottom, *_ in page.get_text("blocks"):
            assert -1 <= left <= right <= page.rect.width + 1, (page.number + 1, left, right)
            assert -1 <= top <= bottom <= page.rect.height + 1, (page.number + 1, top, bottom)
    return "".join(text)


def verify():
    ids = check_sources()
    outputs = {}
    for pdf, src in [("section13-15","section13-15"),("section16","section16"),("main","single")]:
        with fitz.open(HERE / (pdf + ".pdf")) as doc:
            toc = doc.get_toc()
            first = 0
            areas, scopes = {}, list(ids) if pdf == "main" else [pdf]
            for stem in scopes:
                search = "§13等维态射" if stem == "section13-15" else "第四章第四分册"
                index = next(j for j, (_, title, _) in enumerate(toc) if COMPACT(title) == search and j >= first)
                first = index
                start = toc[index][2]
                nex = "第四章第四分册" if stem == "section13-15" else "第四章的接续位置"
                stop = next(p - 1 for _, title, p in toc[index+1:] if COMPACT(title) == nex) if pdf == "main" else len(doc)
                text = checked_pages(doc, start, stop)
                missing = set(ids[stem]) - set(NUMBER.findall(text))
                assert not missing, (pdf, stem, missing)
                if stem == "section13-15":
                    assert all(mark in text for mark in ("参考书目（续）", "记号索引", "术语索引", "原目录", "1964年11月15日"))
                else:
                    assert "NUMDAM" in text and "Gabriel" in text and "16.12.3" in text
                areas[stem] = [start, stop]
                subs = [m.group(1) for _, t, p in toc[index:] if start <= p <= stop
                        and (m := re.match(r"^((?:13|14|15|16)\.\d+)\s", t))]
                wanted = [f"{s}.{k}" for s in ((13,14,15) if stem == "section13-15" else (16,)) for k in range(1,len(MAXIMA[s])+1)]
                assert subs == wanted, (pdf,subs,wanted)
            outputs[pdf] = {"pages":len(doc),"new_content_physical_pages":areas,
                            "pdf_sha256":digest(HERE / (pdf + ".pdf")),
                            "tex_sha256":digest(HERE / (src + ".tex"))}
    return ids, outputs


if __name__ == "__main__":
    ids, outputs = verify()
    record = json.loads((HERE / "CHECKS.json").read_text())
    assert record["numbered_entries"] == ids
    for name, output in outputs.items():
        for field in ("pages","new_content_physical_pages","tex_sha256"):
            assert record["outputs"][name][field] == output[field], (name, field)
    print("Rebuilt TeX, checked chapter bookmarks, physical page bounds and numbered items in all three PDFs.")
