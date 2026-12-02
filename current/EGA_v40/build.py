"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '4259c76f52979965a06eda096459b784ed5019372b93a768f8b561814dcb7a7a'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v39/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v39/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section9-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十九版','第四十版').replace('第8节全译','第9节全译').replace('第8节，预概形的射影极限','第9节，可构造性质')
    head, _, after = block(tail, 'remaining-v39.tex')
    continuation = r"""\head{第四章的接续位置}
第四章第三分册已连译至（9.9.6）证明末。下一处为 EGAIV.3.pdf 物理第94页（原印第95页）页首第10节“雅各布森预概形”及其导言，随后是第10.1小节“拓扑空间的甚稠密子集”和（10.1.1）。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-9}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section9-body.tex\n' + scope + body + '% END section9-body.tex\n'
    full += '% BEGIN remaining-v40.tex\n' + continuation + '% END remaining-v40.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：可构造性质},pdfsubject={第四章第三分册第9节}}
\title{代数几何基础\\[.7em]第四章第三分册\\[.7em]可构造性质}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第四十版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{8}

""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section9.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
