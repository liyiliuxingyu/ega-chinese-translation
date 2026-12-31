"""（13.4，d）一般基底上的邻域与截面处的有限表示。"""
from delta import apply


def revise(book):
    return apply(book, 'r1548')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章　超平面截面}{（13.4，d）一般基底上的邻域与截面处的有限表示}
"""
    body = pre + r'\renewcommand{\newscope}{V-H}' + '\n'
    body += r"\begingroup\def\N{\nu}\def\F{\mathcal F}\def\G{\mathcal G}\def\Ysing{Y^{\mathrm{sing}}}\def\Ysup{Y^{\mathrm{sup\,sing}}}\def\Ys{Y^{\mathrm{sing}}}\def\Ds{Y^{\mathrm{sup\,sing}}}\def\cod{\operatorname{codim}}\def\Supp{\operatorname{Supp}}\def\Gr{\operatorname{Gr}}\def\Proj{\operatorname{Proj}}\def\coprof{\operatorname{coprof}}\def\PD{P^\vee}\def\FF{\mathcal F}\def\GG{\mathcal G}\def\calP{\mathcal P}\def\depth{\operatorname{depth}}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-2.1.8 1548',r'% end ihes-2.1.8 1548')
    body += clip(r'% begin relative-1548',r'% end relative-1548')
    body += r"\endgroup" + '\n'
    return body
