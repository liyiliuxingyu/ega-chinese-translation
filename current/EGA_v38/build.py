"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '1bd26aeda143b594f5d3968be72b3ab579ef9b36d2c80d8aacb40ea350e67a36'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v37/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v37/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section7-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十七版','第三十八版').replace('第6节全译','第7节及第二分册书末资料').replace('第6节，局部诺特预概形的平坦态射','第7节、卓越环与第二分册书末资料')
    head, _, after = block(tail, 'remaining-v37.tex')
    cover = (PROJECT/'fascicle2-cover.tex').read_text(encoding='utf-8').strip() + '\n'
    boundary = '% BEGIN section2-body.tex\n'
    if head.count(boundary) != 1:
        raise ValueError('Ambiguous fascicle start')
    chapter_heading = r'\section*{第四章（续）\quad 概形与概形态射的局部研究}'
    head = head.replace(boundary, '% BEGIN fascicle2-cover.tex\n' + cover + '% END fascicle2-cover.tex\n' + chapter_heading + '\n' + boundary)
    marker = '% END backmatter/old_note_II.tex\n'
    if after.count(marker) != 1:
        raise ValueError("Missing or duplicated volume II leaf boundary")
    after = after.replace(marker, '% BEGIN digital-leaf-II.tex\n\\subsection*{第二卷数字档案附页中译}\n\\textit{底本为 EGAII.pdf 物理第1页。}\n\n高等科学研究所《数学出版物》。亚历山大·格罗滕迪克：《代数几何基础》（与让·迪厄多内合作撰写），第二章《若干类态射的初等整体研究》。高等科学研究所《数学出版物》，第8卷（1961），第5至222页。\\href{http://www.numdam.org/item?id=PMIHES_1961__8__5_0}{数字档案条目}。\n\n\\copyright{} 高等科学研究所《数学出版物》，1961年，保留一切权利。访问该刊的\\href{http://www.ihes.fr/IHES/Publications/Publications.html}{档案}即表示同意其\\href{http://www.numdam.org/legal.php}{一般使用条件}。任何商业性使用或系统性印刷均构成刑事违法行为。对本文件的任何复制或打印均须包含本版权声明。\n\n本文由“古数学文献数字化”项目完成数字化。\\url{http://www.numdam.org/}\n% END digital-leaf-II.tex\n' + marker)
    continuation = r"""\head{第四章的接续位置}
正式第四章第二分册已译至原印末页。下一处为第四章第三分册（EGAIV.3.pdf）物理第1页的数字档案附页，再依次为物理第2页原题名页、第3页出版及缴存说明；物理第4页（原印第5页）起为第四章续题、第8节“预概形的射影极限”、第8.1小节导言和（8.1.1）。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-7}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section7-body.tex\n' + scope + body + '% END section7-body.tex\n'
    full += '% BEGIN remaining-v38.tex\n' + continuation + '% END remaining-v38.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：卓越环与第二分册书末资料},pdfsubject={第四章第二分册第7节与第二分册书末资料}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]卓越环与第二分册书末资料}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十八版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{6}

""" + cover + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section7.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
