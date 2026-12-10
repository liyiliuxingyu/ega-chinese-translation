"""Reproduce the two self-contained XeLaTeX inputs from the checked predecessor."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "EGA_v48" / "single.tex"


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
    prefix, _, rest = block(old, "frontmatter.tex")
    prefix = prefix.replace("第四十八版", "第四十九版")
    prefix = once(prefix, "第四章第20节", "第四章第21节第21.1小节")
    prefix = once(prefix, "正式第四章第四分册第20节", "正式第四章第四分册第21节第21.1小节")
    articles, _, tail = block(rest, "remaining-v48.tex")
    combined = prefix + framed("frontmatter.tex", (HERE / "frontmatter.tex").read_text()) + articles
    stem, title, counter, scope = "section21", "第四章第四分册：除子（导言与21.1）", 20, "IV-21"
    body = r"\renewcommand{\newscope}{" + scope + "}\n" + (HERE / (stem + "-body.tex")).read_text().strip() + "\n"
    combined += framed(stem + "-body.tex", body)
    opening = r"""
\hypersetup{pdftitle={代数几何基础：TITLE}}
\title{代数几何基础\\[.8em]TITLE}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第四十九版}
\begin{document}
\frontmatter\maketitle\tableofcontents
\mainmatter
\setcounter{chapter}{4}
\setcounter{section}{COUNTER}
"""
    opening += r"\head{第四章第四分册　概形与概形态射的局部研究（完）}" + "\n"
    (HERE / (stem + ".tex")).write_text(preamble + opening.replace("TITLE", title).replace("COUNTER", str(counter)) + body + "\\end{document}\n")
    continuation = r"\head{第四章的接续位置}" + "\n" + state["next"]["description"] + "\n下编续收第五卷预备手稿的既有译文。\n"
    (HERE / "single.tex").write_text(combined + framed("remaining-v49.tex", continuation) + tail)


if __name__ == "__main__":
    generate()
