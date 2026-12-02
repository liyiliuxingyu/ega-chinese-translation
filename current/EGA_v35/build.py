"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '5dccf5c7722b04dc8f57be981d3650b3de3812f0cfe67ff3e30593e848056e17'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v34/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v34/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section52-54-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十四版','第三十五版').replace('第5.1小节全译','第5.2至5.4小节全译').replace('第5.1小节，预概形的维数','第5.2至5.4小节，代数预概形、支集与态射像的维数')
    head, _, after = block(tail, 'remaining-v34.tex')
    continuation = r"""\head{第四章的接续位置}
正式第四章已译至附注（5.4.3，ii）末。下一处为第二分册物理第91页（原印第94页）下部，第5.5小节标题及（5.5.1）。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-5}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section52-54-body.tex\n' + scope + body + '% END section52-54-body.tex\n'
    full += '% BEGIN remaining-v35.tex\n' + continuation + '% END remaining-v35.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：代数预概形、支集与态射像的维数},pdfsubject={第四章第二分册第5.2至5.4小节全译}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]代数预概形、支集与态射像的维数}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十五版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{4}
\section{局部诺特预概形的维数、深度与正则性}
\setcounter{subsection}{1}

""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section52-54.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
