"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = 'dc9b674d986a2a5a6db42deb36c096a8884bb96338d9957aded295cc0947bf0f'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v40/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v40/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section10-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第四十版','第四十一版').replace('第9节全译','第10节全译').replace('第9节，可构造性质','第10节，雅各布森预概形')
    head, _, after = block(tail, 'remaining-v40.tex')
    continuation = r"""\head{第四章的接续位置}
第四章第三分册已连译至（10.10.5）末。下一处为 EGAIV.3.pdf 物理第115页（原印第116页）中部第11节“有限表示平坦态射的拓扑性质。平坦性判据”及其导言，包括本页原注（1）；导言续至物理第116页（原印第117页），接第11.1小节及定理（11.1.1）。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-10}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section10-body.tex\n' + scope + body + '% END section10-body.tex\n'
    full += '% BEGIN remaining-v41.tex\n' + continuation + '% END remaining-v41.tex\n' + after
    from witness_edits import insert
    full=insert(full)
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：雅各布森预概形},pdfsubject={第四章第三分册第10节}}
\title{代数几何基础\\[.7em]第四章第三分册\\[.7em]雅各布森预概形}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第四十一版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{9}

""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section10.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
