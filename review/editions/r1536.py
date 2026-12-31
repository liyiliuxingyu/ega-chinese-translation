"""（8.2）末段的两道短斜笔与截面的包含关系。"""
from delta import apply


def revise(book):
    return apply(book, 'r1536')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章　超平面截面}{（8.2）末段的两道短斜笔与截面的包含关系}
"""
    body = pre + r'\renewcommand{\newscope}{V-H}' + '\n'
    body += r"\begingroup\def\PD{P^\vee}\def\FF{\mathcal F}\def\GG{\mathcal G}\def\calP{\mathcal P}\def\depth{\operatorname{depth}}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-2.1.4 1536',r'% end ihes-2.1.4 1536')
    body += r"\endgroup" + '\n'
    return body
