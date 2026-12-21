"""第三卷第二分册命题（6.2.5）无下界情形的截断比较。"""
from delta import apply


def revise(book):
    return apply(book, 'r924')


def reader(book):
    def part(start, stop):
        i = book.index(start)
        return book[i:book.index(stop, i+len(start))].strip() + '\n'
    regular = part(r'\egastatement{11.1.5}{命题}', r'\begin{proof}')
    bounds = part(r'\egastatement{11.3.3}{命题}', r'\begin{proof}')
    j = book.index(r'\egapar{11.4.3}\hypertarget{ss:0:11.4.3}')
    i = book.rindex('可以证明（', book.index(r'\egapar{11.4.2}\hypertarget{ss:0:11.4.2}'), j)
    resolutions = book[i:book.index('\n\n', i)]
    reference = (r'\par\medskip\noindent\hypertarget{ss:0:11.4.2}{}\textbf{（11.4.2）节录}\par{}'
                 + resolutions + '\n')
    selection = part(r'\egap{6.2.1}\hypertarget{hypt:3:6.2.1}', r'\egap{6.2.6}\hypertarget{hypt:3:6.2.6}')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{0}
\markboth{第 0 章　预备知识（续）}{谱序列和双复形}
\noindent\textbf{第 0 章引文节录}\par
""" + regular + bounds + reference + r"""
\clearpage
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{预概形上模复形的超上同调}
\noindent\textbf{第 6.2 小节节录}\par
""" + selection
