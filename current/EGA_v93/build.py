"""Generate both 93rd-edition TeX files from reviewed sources and a pinned book."""
from pathlib import Path
from hashlib import sha256

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'EGA_v92' / 'single.tex'
OLD_SHA = '32043226ae2df6092e6d516eecb00b85c03724a22473e25303745a6635f08e4c'
START = r'\subsection{诺特空间}\hypertarget{heading:0:2.2}{}'
END = '% END chapters/ch0_s3.tex'
PARTS = ('s22', 's31', 's32', 's334', 's35', 's368')
JOIN = r"""% END chapters/ch0_s2.tex

\par

% BEGIN chapters/ch0_s3.tex
\section{层的补充知识}\hypertarget{heading:0:3}{}"""
INTRO = r"""第九十三版逐页回校第一卷原印第23至35页中第0章第2.2小节“诺特空间”和第3节“层的补充知识”，至（3.8.3）末。对读作者清单一、清单二 A 的四条勘误。第27页第2行所指的开集基属于 $U$ 的拓扑，勘误所标条号与正文位置有出入。两处有关有限覆盖与相容性的原注均保留，译者的讨论另标。卷末两种索引照录旧号，并提示与正文的对应关系。

"""
EDITS = (
    ('代数几何基础：第九十二版中文译校合订本', '代数几何基础：第九十三版中文译校合订本'),
    ('第一卷第0章第2.1小节不可约空间回校', '第一卷第0章第2.2小节及第3节回校'),
    ('按内容顺序编排·第九十二版（第0章第2.1小节不可约空间回校）',
     '按内容顺序编排·第九十三版（第0章第2.2小节及第3节回校）'),
    ('第九十二版据第一卷原印第21至22页', INTRO+'第九十二版据第一卷原印第21至22页'),
    ('下一处为第一卷文件第10页、原印第11页，第0章《预备知识》第1节“分式环”，自1.0“环与代数”及（1.0.1）起。',
     '本轮核至第一卷第0章（3.8.3）末。下一处仍在第一卷文件第34页、原印第35页，接第4节“赋环空间”节题、第4.1小节题及（4.1.1）。'),
    ('查阅时须与正文条目核对。',
     r'查阅时须与正文条目核对。原印第217页将 $\psi^*(\G),\psi^*(v),\sigma_\F$ 合引至（0，3.5.5）。逆像记号见（\hyperlink{para:0:3.5.3}{3.5.3}），态射的逆像（正文用 $w$）及 $\sigma_\F$ 见（\hyperlink{para:0:3.5.4}{3.5.4}），（3.5.5）论复合。'),
    ('查阅时请同时参照本书目录和正文。',
     r'查阅时请同时参照本书目录和正文。与预层相伴的层原引（0，3.5.7），定义实见（\hyperlink{para:0:3.5.6}{3.5.6}）。取值于一个范畴的层原引（0，3.1.1），该条给出泛问题，公理 (F) 见（\hyperlink{para:0:3.1.2}{3.1.2}）。'),
)


def base():
    raw = BASE.read_bytes()
    if sha256(raw).hexdigest() != OLD_SHA:
        raise ValueError("v92 source hash")
    return raw.decode('utf-8')


def unit():
    chunks = [(HERE / (p+'.tex')).read_text(encoding='utf-8').strip() for p in PARTS]
    return chunks[0] + '\n\n' + JOIN + '\n' + '\n\n'.join(chunks[1:]) + '\n\n'


def bounds(text):
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
        raise ValueError('Wrong section boundaries')
    return text.index(START), text.index(END)


def documents():
    orig, edited = base(), unit()
    i,j = bounds(orig)
    book = orig[:i] + edited + orig[j:]
    for before, after in EDITS:
        if book.count(before) != 1:
            raise ValueError(before)
        book = book.replace(before, after)
    short = edited
    for target in ['2.1.1', '5.5.1']:
        anchor = r'\hyperlink{para:0:' + target + '}{' + target + '}'
        if short.count(anchor) != 1:
            raise ValueError(anchor)
        short = short.replace(anchor, target)
    preamble = orig.partition('% END preamble.tex\n')[0] + '% END preamble.tex\n'
    booklet = preamble + r'''\hypersetup{pdftitle={代数几何基础：诺特空间与层的补充知识},pdfsubject={第九十三版，第一卷第0章，原印第23至35页}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{-1}
\chapter{预备知识}
\setcounter{section}{1}
\section{不可约空间与诺特空间（续）}\hypertarget{heading:0:2}{}
\setcounter{subsection}{1}
''' + short + END + '\n\\end{document}\n'
    return {'single.tex':book,'sheaves.tex':booklet}


if __name__ == '__main__':
    for name, text in documents().items():
        (HERE/name).write_text(text, encoding='utf-8')
