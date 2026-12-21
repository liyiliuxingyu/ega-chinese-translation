"""第三卷逐项凝聚复形的完备化比较。"""
from delta import apply


def revise(book):
    return apply(book, 'r1004')


def reader(book):
    import re
    def cut(left,right):
        a = book.index(left,book.index('% BEGIN text/ch3_01_05.tex'))
        return book[a:book.index(right,a+len(left))]
    first = cut(r'\egastatement{3.3.2}{推论}',r'\hypertarget{orig:III.1:119}')
    second = cut(r'\egastatement{4.1.7}{推论}',r'\egapar{4.1.7.7}')
    last = cut(r'\egas{7.4.7}{命题}',r'% end r1004')
    part = r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\markboth{第三卷}{完备化比较}
\noindent\textbf{第三卷第一分册　分次模的有限性}\par
\hypertarget{orig:III.1:118}{}
\src{\hyperlink{orig:III.1:118}{118}}
''' + first + r'''
\par\medskip\noindent\textbf{第一比较定理的仿射形式及证明开头}\par
\hypertarget{orig:III.1:125}{}
\src{\hyperlink{orig:III.1:125}{125}、\hyperlink{orig:III.1:126}{126}}
''' + second + r'''
\par\medskip\Needspace{10\baselineskip}
\renewcommand{\newscope}{III-2}
\noindent\textbf{第三卷第二分册　张量积的同调与比较同态}\par
\hypertarget{orig:III.2:57}{}
\src{\hyperlink{orig:III.2:57}{57}}
''' + last
    part = part.replace(r'\hyperlink{para:3:',r'\hyperlink{sample:III:')
    return re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                  lambda m:m[0]+r'\hypertarget{sample:III:'+m[1]+r'}{}\ignorespaces',part)
