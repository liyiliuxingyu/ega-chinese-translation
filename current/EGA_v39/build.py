"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '27251ee27df8bd08ed69225e6f298d17fa2d54ee0c966f1688b459b95dba5dd3'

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v38/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v38/single.tex')
    source = original.decode('utf-8')
    body = (PROJECT/'section8-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十八版','第三十九版').replace('第7节及第二分册书末资料','第8节全译').replace('正式第四章第二分册第7节、卓越环与第二分册书末资料','正式第四章第三分册第8节，预概形的射影极限')
    head, _, after = block(tail, 'remaining-v38.tex')
    continuation = r"""\head{第四章的接续位置}
第四章第三分册已连译至（8.14.3）末。下一处为 EGAIV.3.pdf 物理第53页（原印第54页）中部的第9节“可构造性质”节题、同页导言及第9.1小节“有限扩张原理”；命题（9.1.1）由本页起，续至下一页。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-8}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section8-body.tex\n' + scope + body + '% END section8-body.tex\n'
    full += '% BEGIN remaining-v39.tex\n' + continuation + '% END remaining-v39.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：预概形的射影极限},pdfsubject={第四章第三分册卷首与第8节}}
\title{代数几何基础\\[.7em]第四章第三分册\\[.7em]预概形的射影极限}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十九版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{4}
\setcounter{section}{7}

""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section8.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
