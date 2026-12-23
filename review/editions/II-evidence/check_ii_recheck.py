"""核验第二卷后出勘误、疑点与相应译稿区段。仅读取文件。"""
from __future__ import annotations
import argparse
from collections import defaultdict
import csv
from hashlib import sha256
import io
from pathlib import Path

HASHES = {
    "recheck_corrigenda.csv": "2dd587d3e6475155fda4d2e3f716600d1964e1b501dcc89e8699f47f97905f16",
    "recheck_questions.csv": "1e659461c2a9efd93aa85c6bb77dca8730413e3b4eb780ee8a5c193ce36dd535",
    "recheck_segments.csv": "c466ee2f416dcbd14aac789c06527822c302960e7f4dc60b5ac36f86158f80e7",
    "recheck_sources.csv": "2e80a05070e3dfd7f909055c78780836021072941e87aa29e209e31f049f33a4"
}
BASE = Path(__file__).resolve().parent
BODY = "text/ch2.tex"
INDEX = "backmatter/volume_II.tex"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(text):
    return sha256(text.encode("utf8")).hexdigest()


def read_tables():
    tables = {}
    for name, expected in HASHES.items():
        body = (BASE / name).read_text(encoding="utf-8-sig")
        need(digest(body) == expected, f"{name} 内容或行序已变")
        tables[name] = list(csv.DictReader(io.StringIO(body)))
    return tables


def check_sources(rows, sources):
    files = {}
    for row in rows:
        name = row["原件"]
        expected = row["原件SHA256"]
        need(files.setdefault(name, expected) == expected, name + " 校验值不一致")
    if sources is not None:
        for name, expected in files.items():
            h = sha256()
            with (sources / name).open("rb") as f:
                for data in iter(lambda: f.read(1 << 20), b""):
                    h.update(data)
            need(h.hexdigest() == expected, name + " 底本校验失败")
    return len(files)


def section(lines, name):
    marker = "% BEGIN " + name
    end = "% END " + name
    need(lines.count(marker) == lines.count(end) == 1, name + " 边界不唯一")
    return lines[lines.index(marker) + 1 : lines.index(end)]


class Lookup:
    def __init__(self, lines):
        self.lines = lines
        self.first = defaultdict(list)
        for pos, line in enumerate(lines):
            self.first[digest(line)].append(pos)

    def one(self, count, head, expected, label):
        matches = []
        for pos in self.first.get(head, ()):
            part = self.lines[pos:pos + count]
            if len(part) == count and digest("\n".join(part)) == expected:
                matches.append(pos)
        need(len(matches) == 1, label + " 内容有变、区段缺失或重复")
        return matches[0]


def check_text(text, edition, tables, negative):
    lines = text.splitlines()
    combined = edition == "combined"
    column = "合订" if combined else "分卷"
    segments = tables["recheck_segments.csv"]
    checked = [x for x in segments if combined or x["类别"] == "第二卷"]
    refs = tables["recheck_corrigenda.csv"]
    cases = refs + tables.get("recheck_questions.csv", [])
    ids = {x["编号"] for x in cases}
    need(ids == {x["编号"] for x in checked}, "复核项目与区段不对应")
    sources = {x["原件页标"] for x in tables["recheck_sources.csv"]}
    need(sources == {p for x in cases for p in x["原件页标"].split()}, "原件页标不对应")
    names = {x["源码范围"] for x in checked}
    zones = {name: Lookup(section(lines, name)) for name in names}
    content = "\n".join(zones[BODY].lines + zones[INDEX].lines)
    for row in refs:
        anchor = row["链接目标"]
        link = r"\hyperlink{" + anchor + "}"
        need(content.count(link) == (len(row["译注落页"].split()) if combined else 0),
             row["编号"] + " 回引数量异常")
        if combined:
            if anchor.startswith("errIII:"):
                mark = r"\errIII{" + anchor.split(":")[1] + "}"
            else:
                mark = r"\hypertarget{" + anchor + "}"
            need(text.count(mark) == 1, row["编号"] + " 勘误目标不唯一")
    if combined:
        need(text.count(r"\hypertarget{errIII:#1}") == 1, "清单二 B 的目标定义异常")
    else:
        need(not any("% BEGIN " + x["源码范围"] in lines for x in segments if x["类别"] == "清单"),
             "请用 combined 核验合订稿")
    negative_count = 0
    for r in checked:
        zone = zones[r["源码范围"]]
        count = int(r["行数"])
        title = r["编号"] + " " + r["类别"] + " 第 " + r["段号"] + " 段"
        args = (count, r[column + "首行SHA256"], r[column + "区段SHA256"], title)
        pos = zone.one(*args)
        if negative:
            changed = zone.lines[pos:pos + count]
            changed[count // 2] += "?"
            try:
                Lookup(changed).one(*args)
            except ValueError:
                negative_count += 1
            else:
                raise ValueError(title + " 未能检出变动")
    return len(refs), len(cases)-len(refs), len(checked), negative_count


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("book", type=Path, help="合订稿或第二卷 LaTeX 源码")
    p.add_argument("--edition", required=True, choices=("combined", "volume"))
    p.add_argument("--sources", type=Path, help="提供该目录时核验所列原件的 SHA-256")
    p.add_argument("--self-test", action="store_true", help="在内存中逐段插入一字符，确认可检出")
    a = p.parse_args()
    try:
        tables = read_tables()
        pages = tables["recheck_sources.csv"]
        files = check_sources(pages, a.sources)
        text = a.book.read_text(encoding="utf-8-sig")
        refs, questions, segments, negative = check_text(text, a.edition, tables, a.self_test)
    except (OSError, ValueError, KeyError) as error:
        p.error(str(error))
    print(f"{a.edition} 后出勘误与增补 {refs} 条，另核疑点 {questions} 项，"
          f"源码区段记录 {segments} 条，检出模拟变动 {negative} 处。")
    print(f"附表列原件 {files} 册 {len(pages)} 页。"
          + ("原件文件校验通过。" if a.sources else "本次未校验原件文件。"))


if __name__ == "__main__":
    main()
