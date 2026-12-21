"""第三卷幂零加厚的代数化。"""
from delta import apply


def revise(book):
    return apply(book, 'r1008')


def reader(book):
    import re
    def cut(left,right):
        a = book.index(left,book.index('% BEGIN text/ch3_01_05.tex'))
        return book[a:book.index(right,a+len(left))]
    first = cut(r'\egastatement{4.1.7}{推论}',r'\eproof')
    second = cut(r'\egastatement{5.1.6}{推论}',r'\egastatement{5.1.7}')
    third = cut('因而可用范畴的语言说，对每个诺特进制环',r'\egastatement{5.4.2}')
    last = cut(r'\egastatement{5.4.6}{注记}',r'% end r1008')
    part = r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\markboth{第三卷}{幂零加厚的代数化}
\noindent\textbf{第三卷第一分册　第一比较定理的仿射形式}\par
\hypertarget{orig:III.1:125}{}
\src{\hyperlink{orig:III.1:125}{125}、\hyperlink{orig:III.1:126}{126}}
''' + first + r'''
\par\medskip\noindent\textbf{固有概形上的存在性定理}\par
\hypertarget{orig:III.1:150}{}
\src{\hyperlink{orig:III.1:150}{150}}
''' + second + r'''
\par\medskip\noindent\textbf{定理（5.4.1）之后的定义}\par
\hypertarget{sample:III:5.4.1}{}
\hypertarget{orig:III.1:157}{}
\src{\hyperlink{orig:III.1:157}{157}}
''' + third + r'''
\par\medskip\Needspace{9\baselineskip}
\noindent\textbf{关于幂零根和代数化的原问}\par
\hypertarget{orig:III.1:158}{}
\src{\hyperlink{orig:III.1:158}{158}、\hyperlink{orig:III.1:159}{159}}
''' + last
    part = part.replace(r'\hyperlink{para:3:',r'\hyperlink{sample:III:')
    return re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                  lambda m:m[0]+r'\hypertarget{sample:III:'+m[1]+r'}{}\ignorespaces',part)
