"""初等奇点和剩余域，保留嵌入反例及爆破补证。"""
from delta import apply
import re


def revise(book):
    return apply(book, 'r1080')


def reader(book):
    start = book.index('% BEGIN continuations/v25_section17_67.tex')
    end = book.index('% end r606', start)
    body = book[start:end].strip()
    if body.count(r'\egap{') != 5 or body.count(r'\cmt{V25-S0') != 13:
        raise ValueError('15.3 至 15.7 五条及十三条校记须齐全')
    body = re.sub(r'\\egap\{(15\.[3-7])\}',
                  lambda m: m[0] + r'\hypertarget{r1080:row:' + m[1] + '}{}', body)
    body = re.sub(r'\\hyperlink\{new:V-S:(15\.[3-7])\}',
                  lambda m: r'\hyperlink{r1080:row:' + m[1] + '}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-S}
\markboth{第五章　超奇异零点}{初等奇点与几何初等奇点}
\source{法稿第 160 页（15.3）起，接第 159、158 页。第 25 号稿第 163 至 165 面。合订英译第 76 页（15.3）起至第 77 页末}
""" + body + '\n'
