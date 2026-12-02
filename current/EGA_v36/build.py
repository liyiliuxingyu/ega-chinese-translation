"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '7fade47285fa4040f5bf0aaaf7f5b4918c59f992aeb69e98237caa98f1509726'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v35/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v35/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section55-513-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十五版','第三十六版').replace('第5.2至5.4小节全译','第5节全译').replace('第5.2至5.4小节，代数预概形、支集与态射像的维数','第5节，局部诺特预概形的维数、深度与正则性')
    head, _, after = block(tail, 'remaining-v35.tex')
    # Compare the quoted conditions to III.2 list II, entries 26 and 27.
    err_start, errata, err_end = block(after, 'backmatter/errata_III_2.tex')
    repairs = [
        (r'将“$\F$ 与 $\G$ 的支集在 $Y$ 上固有”', r'将“$\F$ 与 $\HH$ 的支集在 $Y$ 上固有”'),
        (r'若 $\F$ 是其支集在 $Y$ 上固有的凝聚', r'若 $\HH$ 是其支集在 $Y$ 上固有的凝聚'),
        (r'均有 $R^if_*(\F(n))=0$', r'均有 $R^if_*(\HH(n))=0$')
    ]
    for old, new in repairs:
        if errata.count(old) != 1:
            raise ValueError('Could not identify the passage in III.2 list II')
        errata = errata.replace(old,new)
    after = err_start + '% BEGIN backmatter/errata_III_2.tex\n' + errata + '% END backmatter/errata_III_2.tex\n' + err_end
    continuation = r"""\head{第四章的接续位置}
正式第四章第5节已译至（5.13.8）证明末。下一处为第二分册物理第131页（原印第134页）下部，第6节“局部诺特预概形的平坦态射”节题与导言。导言跨页，继而为第6.1小节。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-5}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section55-513-body.tex\n' + scope + body + '% END section55-513-body.tex\n'
    full += '% BEGIN remaining-v36.tex\n' + continuation + '% END remaining-v36.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：局部诺特预概形的维数、深度与正则性（续）},pdfsubject={第四章第二分册第5.5至5.13小节全译}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]局部诺特预概形的维数、深度与正则性（续）}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十六版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{4}
\section{局部诺特预概形的维数、深度与正则性}
\setcounter{subsection}{4}

""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section55-513.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
