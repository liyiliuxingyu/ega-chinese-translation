"""Generate the two self-contained XeLaTeX sources from the verified predecessor and the new text."""
import argparse
import hashlib
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
PREVIOUS_SOURCE_SHA256 = '61e4bb9cc593891863e9c561339d94b15be02982fe9cd0c23661302f2d8db860'

OLDER_CORRECTIONS = [
    ('若 $X$ 拟紧，则在 $X$ 中逆紧的每个开子集都拟紧。',
     '若 $X$ 拟紧，则在 $X$ 中逆紧的每个子集都拟紧。\\footnote{作者后出勘误，见第三卷第二分册《勘误与增补》清单二B第22项，页眉第89页（连续印页221）。初版在“子集”前有“开”字。}'),
    ("为到阿贝尔范畴 $C''$ 的加性协变双函子。若 $L_\\bullet,L'_\\bullet$",
     "为到阿贝尔范畴 $C''$ 的加性协变双函子，且对于 $C$ 的每个投射对象 $P$，函子 $A'\\mapsto T(P,A')$ 在 $C'$ 中正合；对于 $C'$ 的每个投射对象 $P'$，函子 $A\\mapsto T(A,P')$ 在 $C$ 中正合。\\footnote{作者后出勘误，见第三卷第二分册《勘误与增补》清单二B第23项，页眉第89页（连续印页221）。两项正合性条件由作者增入。}若 $L_\\bullet,L'_\\bullet$"),
    ('本命题的有限性假设与若干次数范围已有作者正式修正。 参见',
     '本命题按作者勘误修正（i）、（ii）、（iv）及证明中使用（13.7.4）的次数。初版在（i）、（iv）和该处证明中也取次数 $n+1$，而（ii）只断言次数 $n$ 的有限性。参见'),
    ('射影系统 $(\\mathrm R^nT(A_k))_k$ 与 $(\\mathrm R^{n+1}T(A_k))_k$ 满足（ML）。',
     '射影系统 $(\\mathrm R^nT(A_k))_{k\\in\\Z}$ 满足（ML）。'),
    ("则 $\\mathrm R'^nT(\\mathbf A)$ 是有限型 $S$-模。",
     "则 $\\mathrm R'^nT(\\mathbf A)$ 与 $\\mathrm R'^{n+1}T(\\mathbf A)$ 均为有限型 $S$-模。"),
    ('$p+q=n$ 或 $p+q=n+1$ 时，射影系统 $(E_r^{pq}(\\mathbf A))_r$ 最终常值。',
     '$p+q=n$ 时，射影系统 $(E_r^{pq}(\\mathbf A))_r$ 最终常值。'),
    ('因而（13.7.4）的条件 a）对 $n,n+1$ 成立，这已证明（i）。',
     '因而（13.7.4）的条件 a）对 $n$ 成立，这已证明（i）。'),
    ("设 $u:X\\to Y$ 为分离有限型态射，$v:Y'\\to Y$ 为平坦预概形态射",
     "设 $u:X\\to Y$ 为分离拟紧态射\\footnote{作者后出勘误，见第三卷第二分册《勘误与增补》清单二B第25项，页眉第89页（连续印页221）。初版作“分离有限型态射”。}，$v:Y'\\to Y$ 为平坦预概形态射"),
    ('\\errIII{24}（$0_{\\mathrm{III}}$，13.7.7）的陈述不准确，须作如下修改：第78页第6行，删去“以及 $(R^{n+1}u(A_i))_{i\\in I}$”；同页第7行，将“$R^nu(A)$ 是有限型 $S$-模”改为“$R^nu(A)$ 与 $R^{n+1}u(A)$ 均为有限型 $S$-模”；同页第12--13行，删去“以及 $p+q=n+1$”。证明中，第78页第23行，删去“以及对于 $n+1$”。',
     "\\errIII{24}（$0_{\\mathrm{III}}$，13.7.7）的陈述不准确，须作如下修改：第78页第6行，删去“以及 $(\\mathrm R^{n+1}T(A_k))_{k\\in\\Z}$”；同页第7行，将“$\\mathrm R'^nT(\\mathbf A)$ 是有限型 $S$-模”改为“$\\mathrm R'^nT(\\mathbf A)$ 与 $\\mathrm R'^{n+1}T(\\mathbf A)$ 均为有限型 $S$-模”；同页第12--13行，删去“以及 $p+q=n+1$”。证明中，第78页第23行，删去“以及对于 $n+1$”。"),
]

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
    parser.add_argument('--base', type=Path, default=PROJECT.parent/'EGA_v36/single.tex')
    args = parser.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PREVIOUS_SOURCE_SHA256:
        raise ValueError('Expected the unmodified EGA_v36/single.tex')
    source = original.decode('utf-8')
    # III.2, list II B, items 22 through 25. Verify every old reading before revising it.
    for old, new in OLDER_CORRECTIONS:
        if source.count(old) != 1:
            raise ValueError('Unexpected source text for the III.2 corrections')
        source = source.replace(old, new)
    body = (PROJECT/'section6-body.tex').read_text(encoding='utf-8').strip() + '\n'
    front = (PROJECT/'frontmatter.tex').read_text(encoding='utf-8')
    before, _, tail = block(source, 'frontmatter.tex')
    # Replace only the active title and front matter, preserving every historical version record.
    before = before.replace('第三十六版','第三十七版').replace('第5节全译','第6节全译').replace('第5节，局部诺特预概形的维数、深度与正则性','第6节，局部诺特预概形的平坦态射')
    head, _, after = block(tail, 'remaining-v36.tex')
    continuation = r"""\head{第四章的接续位置}
正式第四章第6节已译至（6.15.11，ii）末。下一处为第二分册物理第179页（原印第182页）上部反例结束后的第7节“诺特局部环与其完备化的关系。卓越环”节题及导言。物理第180页（原印第183页）起为第7.1小节及定义（7.1.1）。

下编继续收入第五卷预备手稿的既有译校成果。原稿未完成的证明、边注和划销文字保留各自的状态。
"""
    scope = r'\renewcommand{\newscope}{IV-6}' + '\n'
    full = before + '% BEGIN frontmatter.tex\n' + front + '% END frontmatter.tex\n' + head
    full += '% BEGIN section6-body.tex\n' + scope + body + '% END section6-body.tex\n'
    full += '% BEGIN remaining-v37.tex\n' + continuation + '% END remaining-v37.tex\n' + after
    (PROJECT/'single.tex').write_text(full, encoding='utf-8')
    _, preamble, _ = block(source, 'preamble.tex')
    separate = preamble + r"""
\hypersetup{pdftitle={代数几何基础：局部诺特预概形的平坦态射},pdfsubject={第四章第二分册第6节全译}}
\title{代数几何基础\\[.7em]第四章第二分册\\[.7em]局部诺特预概形的平坦态射}
\author{A. 格罗滕迪克著，与 J. 迪厄多内合作撰写}
\date{中文译校第三十七版}
\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究（续）}
\setcounter{section}{5}

""" + scope + body + r'\end{document}' + '\n'
    (PROJECT/'section6.tex').write_text(separate, encoding='utf-8')

if __name__ == '__main__':
    main()
