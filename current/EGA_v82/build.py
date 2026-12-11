"""Reproduce the two self-contained XeLaTeX inputs from the checked predecessor."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "EGA_v81" / "single.tex"
PREVIOUS_SECTION = HERE.parent / "EGA_v49" / "section21-body.tex"
PREVIOUS_INCREMENT_2 = HERE.parent / "EGA_v50" / "section21-2-body.tex"
PREVIOUS_INCREMENT_3 = HERE.parent / "EGA_v51" / "section21-3-body.tex"
PREVIOUS_INCREMENT_4 = HERE.parent / "EGA_v52" / "section21-4-body.tex"
PREVIOUS_INCREMENT_5 = HERE.parent / "EGA_v53" / "section21-5-body.tex"
PREVIOUS_INCREMENT_6 = HERE.parent / "EGA_v54" / "section21-6-body.tex"
PREVIOUS_INCREMENT_7 = HERE.parent / "EGA_v55" / "section21-7-body.tex"
PREVIOUS_INCREMENT_8 = HERE.parent / "EGA_v56" / "section21-8-body.tex"
PREVIOUS_INCREMENT_9 = HERE.parent / "EGA_v57" / "section21-9-body.tex"
PREVIOUS_INCREMENT_10A = HERE.parent / "EGA_v58" / "section21-10a-body.tex"
PREVIOUS_INCREMENT_10B = HERE.parent / "EGA_v59" / "section21-10b-body.tex"
PREVIOUS_INCREMENT_10C = HERE.parent / "EGA_v60" / "section21-10c-body.tex"
PREVIOUS_INCREMENT_10D = HERE.parent / "EGA_v61" / "section21-10d-body.tex"
PREVIOUS_INCREMENT_10E11 = HERE.parent / "EGA_v62" / "section21-10e-11-body.tex"
PREVIOUS_INCREMENT_12A = HERE.parent / "EGA_v63" / "section21-12a-body.tex"
PREVIOUS_INCREMENT_12B = HERE.parent / "EGA_v64" / "section21-12b-body.tex"
PREVIOUS_INCREMENT_12C = HERE.parent / "EGA_v65" / "section21-12c-body.tex"
PREVIOUS_INCREMENT_12D = HERE.parent / "EGA_v66" / "section21-12d-body.tex"
PREVIOUS_INCREMENT_13A = HERE.parent / "EGA_v67" / "section21-13a-body.tex"
PREVIOUS_INCREMENT_13B = HERE.parent / "EGA_v68" / "section21-13b-body.tex"
PREVIOUS_INCREMENT_13C = HERE.parent / "EGA_v69" / "section21-13c-body.tex"
PREVIOUS_INCREMENT_13D = HERE.parent / "EGA_v70" / "section21-13d-body.tex"
PREVIOUS_INCREMENT_13E = HERE.parent / "EGA_v71" / "section21-13e-body.tex"
PREVIOUS_INCREMENT_13F = HERE.parent / "EGA_v72" / "section21-13f-body.tex"
PREVIOUS_INCREMENT_13G = HERE.parent / "EGA_v73" / "section21-13g-body.tex"
PREVIOUS_INCREMENT_13H = HERE.parent / "EGA_v74" / "section21-13h-body.tex"
PREVIOUS_INCREMENT_13I = HERE.parent / "EGA_v75" / "section21-13i-body.tex"
PREVIOUS_INCREMENT_14A = HERE.parent / "EGA_v76" / "section21-14a-body.tex"
PREVIOUS_INCREMENT_14B = HERE.parent / "EGA_v77" / "section21-14b-body.tex"
PREVIOUS_INCREMENT_14C = HERE.parent / "EGA_v78" / "section21-14c-body.tex"
PREVIOUS_INCREMENT_14D = HERE.parent / "EGA_v79" / "section21-14d-body.tex"
PREVIOUS_INCREMENT_15A = HERE.parent / "EGA_v80" / "section21-15a-body.tex"
PREVIOUS_INCREMENT_15B = HERE.parent / "EGA_v81" / "section21-15b-body.tex"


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
    prefix = prefix.replace("第八十一版", "第八十二版")
    prefix = once(prefix, "正式第四章第四分册第21节至（21.15.4）", "正式第四章第四分册第21节至（21.15.5）")
    prefix = once(prefix, "第四章第21节至（21.15.4）", "第四章第21节至（21.15.5）")
    articles, _, tail = block(rest, "remaining-v81.tex")
    combined = prefix + framed("frontmatter.tex", (HERE / "frontmatter.tex").read_text()) + articles
    stem, title, counter, scope = "section21", "第四章第四分册：除子（导言与21.1—21.15.5）", 20, "IV-21"
    increment = (HERE / "section21-15c-body.tex").read_text().strip() + "\n"
    body = r"\renewcommand{\newscope}{" + scope + "}\n" + increment
    combined += framed("section21-15c-body.tex", body)
    standalone_body = (
        r"\renewcommand{\newscope}{" + scope + "}\n"
        + PREVIOUS_SECTION.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_2.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_3.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_4.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_5.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_6.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_7.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_8.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_9.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_10A.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_10B.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_10C.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_10D.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_10E11.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_12A.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_12B.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_12C.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_12D.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13A.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13B.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13C.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13D.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13E.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13F.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13G.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13H.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_13I.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_14A.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_14B.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_14C.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_14D.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_15A.read_text().strip() + "\n"
        + PREVIOUS_INCREMENT_15B.read_text().strip() + "\n"
        + increment
    )
    opening = r"""
\hypersetup{pdftitle={代数几何基础：TITLE}}
\title{代数几何基础\\[.8em]TITLE}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第八十二版}
\begin{document}
\frontmatter\maketitle\tableofcontents
\mainmatter
\setcounter{chapter}{4}
\setcounter{section}{COUNTER}
"""
    opening += r"\head{第四章第四分册　概形与概形态射的局部研究（完）}" + "\n"
    (HERE / (stem + ".tex")).write_text(preamble + opening.replace("TITLE", title).replace("COUNTER", str(counter)) + standalone_body + "\\end{document}\n")
    continuation = r"\head{第四章的接续位置}" + "\n" + state["next"]["description"] + "\n下编续收第五卷预备手稿的既有译文。\n"
    (HERE / "single.tex").write_text(combined + framed("remaining-v82.tex", continuation) + tail)


if __name__ == "__main__":
    generate()
