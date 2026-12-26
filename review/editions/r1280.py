"""补稿第 5、6 页与异本的第 22、23 页。"""
from delta import apply


def revise(book):
    return apply(book, 'r1280')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{补稿第 5、6 页与异本的第 22、23 页}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += r'\begingroup\def\Sym{\operatorname{Sym}}\noindent\textbf{奇异集与超奇异集补稿（续）}\par\medskip' + '\n'
    body += clip('另一方面，已经在' + r'\hyperlink{leaf:VS:F:109}', r'\noindent\textbf{译者补证（二次项的分解与不变性）。}')
    body += r'\endgroup' + '\n'
    body += clip('% begin r750', r'\source{蒙彼利埃第 25 号档案，第 171 页末段至第 173 页')
    body += r'\source{蒙彼利埃第 25 号档案，第 171 页末段至第 172 页，左下 170、171，补稿第 5 页末至第 6 页}' + '\n'
    body += clip(r'\noindent\textbf{原文续。}最后，可以明说以下情形。', r'\noindent\hypertarget{leaf:VS:M25:173}')
    body += r'\endgroup' + '\n'
    for tag in ('V25-SUP012','V25-SUP014','V25-SUP015','V25-SUP016','V25-SUP017','V25-SUP018'):
        assert body.count(r'\cmt{'+tag+'}')==1
    return body
