"""Recreate the book and separately typeset chapter excerpt from the preceding edition."""
from pathlib import Path
import hashlib
import json

here = Path(__file__).resolve().parent
state = json.loads((here / "edition.json").read_text())
v, section = state["edition"], state["section"]
prev = here.parent / f"EGA_v{v - 1}" / "single.tex"
assert hashlib.sha256(prev.read_bytes()).hexdigest() == state["previous_tex_sha256"]
original = prev.read_text()

def block(s, name):
    first, last = '% BEGIN '+name+'\n', '% END '+name+'\n'
    assert s.count(first) == s.count(last) == 1, name
    a, rest = s.split(first)
    b, c = rest.split(last)
    return a, b, c

def wrap(name, contents):
    return '% BEGIN '+name+'\n'+contents.rstrip()+'\n% END '+name+'\n'

prefix, _, rest = block(original, "frontmatter.tex")
older, _, tail = block(rest, f'remaining-v{v-1}.tex')
for old, new in state['title_replacements']:
    assert prefix.count(old) >= 1, old
    prefix = prefix.replace(old,new)
bodyname = f'section{section}-body.tex'
scope = r'\renewcommand{\newscope}{IV-' + str(section) + '}\n'
body = scope + (here/bodyname).read_text().strip()+'\n'
continuation = r'\head{第四章的接续位置}' + '\n' + state['end_and_next']+'\n\n下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。\n'
full = prefix + wrap('frontmatter.tex',(here/'frontmatter.tex').read_text()) + older + wrap(bodyname,body) + wrap(f'remaining-v{v}.tex',continuation) + tail
(here/'single.tex').write_text(full)
_, pre, _ = block(original,'preamble.tex')
part = pre + r"""
\hypersetup{pdftitle={代数几何基础：TITLE},pdfsubject={第四章第三分册第SECTION节}}
\title{代数几何基础\\[.7em]第四章第三分册\\[.7em]TITLE}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第EDITION版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{BEFORE}
""".replace('TITLE', state['title']).replace('SECTION',str(section)).replace('EDITION',str(v)).replace('BEFORE',str(section-1)) + body + r'\end{document}'+'\n'
(here/f'section{section}.tex').write_text(part)
