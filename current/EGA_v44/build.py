"""Reproduce the three self-contained XeLaTeX inputs from the checked predecessor."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "EGA_v43" / "single.tex"


def block(text, name):
    start = "% BEGIN " + name + "\n"
    stop = "% END " + name + "\n"
    if text.count(start) != 1 or text.count(stop) != 1:
        raise ValueError("ambiguous or absent source block: " + name)
    before, rest = text.split(start)
    body, after = rest.split(stop)
    return before, body, after


def framed(name, text):
    return "% BEGIN " + name + "\n" + text.strip() + "\n% END " + name + "\n"


def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("ambiguous or absent replacement: " + old[:90])
    return text.replace(old, new)


def generate():
    state = json.loads((HERE / "edition.json").read_text())
    if hashlib.sha256(PREVIOUS.read_bytes()).hexdigest() != state["previous_tex_sha256"]:
        raise ValueError("predecessor single.tex does not match the verified edition")
    old = PREVIOUS.read_text()
    _, preamble, _ = block(old, "preamble.tex")
    for edit in json.loads((HERE / "old-readings.json").read_text()):
        old = once(old, edit["old"], edit["new"])
    _, iii2, _ = block(old, "backmatter/volume_III_2.tex")
    short = iii2[iii2.index(r"\noindent\textbf{书名。}"):iii2.index(r"\NewNote{以下保留本分册")]
    old = once(old, short, (HERE / "volume-III-2-front.tex").read_text().strip() + "\n\n")
    prefix, _, rest = block(old, "frontmatter.tex")
    prefix = prefix.replace("第四十三版", "第四十四版")
    prefix = once(prefix, "第四章第12节全译", "第四章第13至16节")
    prefix = once(prefix, "正式第四章第三分册第12节，有限表示平坦态射的纤维研究",
                  "第四章第三分册第13至15节和书末，第四分册卷首和第16节")
    articles, _, tail = block(rest, "remaining-v43.tex")
    combined = prefix + framed("frontmatter.tex", (HERE / "frontmatter.tex").read_text()) + articles
    for stem, title, counter, scope in [
        ("section13-15", "第四章第三分册：第13至15节与书末", 12, "IV-13-15"),
        ("section16", "第四章第四分册：微分不变量。微分光滑态射", 15, "IV-16"),
    ]:
        body = r"\renewcommand{\newscope}{" + scope + "}\n" + (HERE / (stem + "-body.tex")).read_text().strip() + "\n"
        combined += framed(stem + "-body.tex", body)
        opening = r"""
\hypersetup{pdftitle={代数几何基础：TITLE}}
\title{代数几何基础\\[.8em]TITLE}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第四十四版}
\begin{document}
\frontmatter\maketitle\tableofcontents
\mainmatter
\setcounter{chapter}{4}
\setcounter{section}{COUNTER}
"""
        if stem == "section13-15":
            opening += r"\head{第四章第三分册　概形与概形态射的局部研究（续）}" + "\n"
        (HERE / (stem + ".tex")).write_text(preamble + opening.replace("TITLE", title).replace("COUNTER", str(counter)) + body + "\\end{document}\n")
    continuation = r"\head{第四章的接续位置}" + "\n" + state["next"]["description"] + "\n下编续收第五卷预备手稿的既有译文。\n"
    (HERE / "single.tex").write_text(combined + framed("remaining-v44.tex", continuation) + tail)


if __name__ == "__main__":
    generate()
