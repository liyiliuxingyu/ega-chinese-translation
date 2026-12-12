"""Reproduce the two self-contained XeLaTeX inputs from checked edition 85."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "EGA_v85" / "single.tex"
PREVIOUS_SECTION = HERE.parent / "EGA_v85" / "section21.tex"
BODY = "section21-backmatter-a-body.tex"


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


def updated_section_base():
    text = PREVIOUS_SECTION.read_text()
    old = "第四章第四分册：除子（导言与21.1—21.15.9）"
    if text.count(old) != 2:
        raise ValueError("unexpected standalone title count")
    text = text.replace(old, "第四章第四分册：除子（正文及参考书目[41]—[44]）")
    text = once(text, "中文译校第八十五版", "中文译校第八十六版")
    return text


def generate():
    state = json.loads((HERE / "edition.json").read_text())
    if hashlib.sha256(PREVIOUS.read_bytes()).hexdigest() != state["previous_tex_sha256"]:
        raise ValueError("predecessor single.tex does not match the verified edition")

    old = PREVIOUS.read_text()
    prefix, _, rest = block(old, "frontmatter.tex")
    prefix = prefix.replace("第八十五版", "第八十六版")
    prefix = once(prefix, "正式第四章第四分册第21节至（21.15.9）",
                  "正式第四章第四分册正文及参考书目[41]至[44]")
    prefix = once(prefix, "第四章第21节至（21.15.9）",
                  "第四章第21节及第四分册参考书目[41]至[44]")
    articles, _, tail = block(rest, "remaining-v85.tex")
    combined = prefix + framed("frontmatter.tex", (HERE / "frontmatter.tex").read_text()) + articles

    increment = (HERE / BODY).read_text().strip() + "\n"
    body = r"\renewcommand{\newscope}{IV-21}" + "\n" + increment
    combined += framed(BODY, body)
    continuation = (
        r"\head{第四章的接续位置}" + "\n"
        + state["next"]["description"]
        + "\n下编续收第五卷预备手稿的既有译文。\n"
    )
    (HERE / "single.tex").write_text(
        combined + framed("remaining-v86.tex", continuation) + tail
    )

    section = updated_section_base()
    end = "\\end{document}\n"
    if section.count(end) != 1:
        raise ValueError("ambiguous section21 document end")
    (HERE / "section21.tex").write_text(section.replace(end, body + end))


if __name__ == "__main__":
    generate()
