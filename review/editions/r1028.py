"""第二卷无穷远处的限制与一次可逆元。"""
from delta import apply


def revise(book):
    return apply(book, 'r1028')


def reader(book):
    import re
    def cut(left,right):
        a = book.index(left,book.index('% BEGIN text/ch2.tex'))
        return book[a:book.index(right,a+len(left))]
    first = cut(r'\egastatement{8.6.4}{推论}',r'\subsection{投影锥的爆破}')
    second = cut(r'\egastatement{8.12.2}{命题}',r'\egapar{8.12.4}')
    last = cut(r'\egastatement{8.12.8}{命题}',r'% end r1028')
    part = r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{2}
\markboth{第二卷}{无穷远处的限制}
\noindent\textbf{第二卷　分次代数的条件}\par
\hypertarget{orig:II:173}{}
\src{\hyperlink{orig:II:173}{173}}
''' + first + r'''
\par\medskip\Needspace{12\baselineskip}
\noindent\textbf{无穷远处与去顶点锥上的比较}\par
\hypertarget{orig:II:192}{}
\src{\hyperlink{orig:II:192}{192}、\hyperlink{orig:II:193}{193}}
''' + second + r'''
\par\medskip\Needspace{11\baselineskip}
\noindent\textbf{同构的判别}\par
\hypertarget{orig:II:194}{}
\src{\hyperlink{orig:II:194}{194}、\hyperlink{orig:II:195}{195}}
''' + last
    part = part.replace(r'\hyperlink{para:2:',r'\hyperlink{sample:II:')
    return re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
        lambda m:m[0]+r'\hypertarget{sample:II:'+(m[1] or m[2])+r'}{}\ignorespaces',part)
