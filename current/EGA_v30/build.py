"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = 'ad6a5c33a5cce3256e707a54da8303072ac96b35499362ab6b8394a08a395c28'

def block(text, name):
    start = '% BEGIN ' + name + '\n'
    end = '% END ' + name + '\n'
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError('Ambiguous source markers for ' + name)
    before, rest = text.split(start)
    content, after = rest.split(end)
    return before, content, after

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v29/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v29/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section3-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第二十九版', '第三十版').replace('第四章第2节全译', '第四章第3节全译').replace('正式第四章第二分册第2节，基变换与平坦性', '正式第四章第二分册第3节，相伴素循环与准素分解')
    head, _, after = block(tail, 'remaining-v29.tex')
    continuation = r"""\head{第四章的接续位置}
第二分册第3节至命题（3.4.9）的归纳证明末完。下一处是第二分册物理第49页（原印第52页）的第4节“代数预概形的基域变换”。该页先有第4.1小节“代数预概形的维数”的标题，接两段导言和定义（4.1.1）。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-3}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section3-body.tex\n' + scope + body + '% END section3-body.tex\n'
    full += '% BEGIN remaining-v30.tex\n' + continuation + '% END remaining-v30.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：相伴素循环与准素分解},pdfsubject={第四章第二分册第3节中文全译}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]相伴素循环与准素分解}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{2}
""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section3.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
