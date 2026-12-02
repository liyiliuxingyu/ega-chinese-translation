"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '8f6c08b4cd7f8effe317ff24bfbec5bd753d4a7641d9861323a28563d1403e7f'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v32/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v32/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section43-49-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十二版','第三十三版').replace('第4.2小节全译','第4节全译').replace('第4.2小节，代数预概形上的相伴素循环','第4节，代数预概形的基域变换')
    head, _, after = block(tail, 'remaining-v32.tex')
    continuation = r"""\head{第四章的接续位置}
正式第四章已译至（4.9.7）证明末。从第二分册物理第83页（原印第86页）第5节标题、导言及第5.1小节（5.1.1）续译。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-4}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section43-49-body.tex\n' + scope + body + '% END section43-49-body.tex\n'
    full += '% BEGIN remaining-v33.tex\n' + continuation + '% END remaining-v33.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：代数预概形的基域变换（续）},pdfsubject={第四章第二分册第4.3至4.9小节全译}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]代数预概形的基域变换（续）}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十三版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{3}
\section{代数预概形的基域变换}
\setcounter{subsection}{2}
""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section43-49.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
