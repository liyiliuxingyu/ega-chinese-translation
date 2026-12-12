"""Rebuild the v92 book and the self-contained §2.1 booklet from v91."""
from pathlib import Path
from hashlib import sha256

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'EGA_v91' / 'single.tex'
OLD_SHA = 'a9bf7b494324a88e82846c7d081eb3a3d8d06e4006f3ba52202063d9d6802b79'
START = r'\subsection{不可约空间}\hypertarget{heading:0:2.1}{}' + '\n'
END = '% Begin the second subsection with its opening definition.'
NOTES = ('第九十二版据第一卷原印第21至22页逐条回校第0章第2.1小节“不可约空间”，'
         '自（2.1.1）至（2.1.8）。另据第二卷书末清单一核对（0，2.1.3）与（0，2.1.6）：'
         '前者为断字订正；后者的替换式按字面与本条结论矛盾，故正文保留初印成立的定义，'
         '同时明录清单字面与译者判定。原印（2.1.8）末句的大写 $Y$ 依上下文订为小写 $y$。\n\n')


def check(ok, why):
    if not ok:
        raise ValueError(why)


def base():
    raw = BASE.read_bytes()
    check(sha256(raw).hexdigest() == OLD_SHA, 'v91 source hash')
    return raw.decode('utf-8')


def old_unit(text):
    check(text.count(START) == 1 and text.count(END) == 1, 'section markers')
    return START + text.split(START, 1)[1].split(END, 1)[0]


def unit():
    return (HERE / 's21.tex').read_text(encoding='utf-8').strip() + '\n\n'


def documents():
    original = base()
    reviewed = unit()
    old = old_unit(original)
    check(original.count(old) == 1, 'old §2.1 block')
    book = original.replace(old, reviewed)
    for before, after in [
        ('代数几何基础：第九十一版中文译校合订本', '代数几何基础：第九十二版中文译校合订本'),
        ('第一卷第0章第1节分式环回校', '第一卷第0章第2.1小节不可约空间回校'),
        ('按内容顺序编排·第九十一版（第0章第1节分式环回校）',
         '按内容顺序编排·第九十二版（第0章第2.1小节不可约空间回校）'),
        ('第九十一版据第一卷原印第11至20页逐条回校', NOTES + '第九十一版据第一卷原印第11至20页逐条回校')]:
        check(book.count(before) == 1, before)
        book = book.replace(before, after)

    preamble, _ = original.split('% END preamble.tex\n', 1)
    preamble += '% END preamble.tex\n'
    standalone = preamble + r'''\hypersetup{pdftitle={代数几何基础：第0章第2.1小节 不可约空间},pdfsubject={中文译校第九十二版，原印第21至22页}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{-1}
\chapter{预备知识}
\setcounter{section}{1}
\section{不可约空间；诺特空间}\hypertarget{heading:0:2}{}
''' + reviewed + '\n\\end{document}\n'
    check(reviewed in book and reviewed in standalone, 'reviewed block mismatch')
    return {'single.tex': book, 'irreducible.tex': standalone}


if __name__ == '__main__':
    for file, text in documents().items():
        (HERE / file).write_text(text, encoding='utf-8')
