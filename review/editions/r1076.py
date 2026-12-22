"""稿本 IV.17.15 的术语、两种判别式及初等增广。"""
from delta import apply
import re


def revise(book):
    return apply(book, 'r1076')


def reader(book):
    start = book.index('% begin r598')
    end = book.index('% END continuations/v25_section17_66.tex', start)
    body = book[start:end].strip()
    if body.count(r'\ednote{') != 3 or body.count(r'\egap{') != 2:
        raise ValueError('须保留三条英译者注及两条编号的定义')
    body = body.replace('法稿第 112 至 115 页，续接第 160、159、158 页。第 25 号稿第 159 至 165 页。',
                        '法稿第 112 至 115 页及第 160 页开头。第 25 号稿第 159 至 163 页上部。')
    body = re.sub(r'\\egap\{(15\.[12])\}',
                  lambda m: m[0] + r'\hypertarget{r1076:row:' + m[1] + '}{}', body)
    body = body.replace(r'\hyperlink{new:V-S:15.', r'\hyperlink{r1076:row:15.')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-S}
""" + body + '\n'
