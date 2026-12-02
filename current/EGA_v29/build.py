"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '1811e26146cd60d8590d3fd349cc684e8b9d55a36bc8187ea4bc5e943c8efa5e'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v28/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v28/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section2-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第二十八版', '第二十九版').replace('第四章第1节与预备手稿第三篇回校', '第四章第2节全译').replace('第四章第1节与预备手稿第三篇完整法英回校、订正及原错脚注', '正式第四章第二分册第2节，基变换与平坦性')
    head, _, after = block(tail, 'continuations/v28_remaining.tex')
    continuation = r"""\head{第四章的接续位置}
第二分册第2节在（2.8.6）“这是（2.8.4）和（2.8.5）的推论”一句结束。接下来是本分册物理第33页（原印第36页）第3节“相伴素循环与准素分解”的导言，随后为定义（3.1.1）。原分册后面的内容和后续分册仍待翻译。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-2}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section2-body.tex\n' + scope + body + '% END section2-body.tex\n'
    full += '% BEGIN remaining-v29.tex\n' + continuation + '% END remaining-v29.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：基变换与平坦性},pdfsubject={第四章第二分册第2节中文全译}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]基变换与平坦性}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第二十九版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{1}
""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section2.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
