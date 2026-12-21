"""第二卷 Grauert 判别准则中形式分裂条件的省略。"""
from delta import apply


def revise(book):
    return apply(book, 'r1012')


def reader(book):
    import re
    def cut(left,right):
        a = book.index(left,book.index('% BEGIN text/ch2.tex'))
        return book[a:book.index(right,a+len(left))]
    first = cut(r'\egastatement{8.9.4}{命题}',r'\par\smallskip\Needspace')
    middle = cut(r'\egastatement{8.10.1}{引理}',r'\egastatement{8.10.7}{注记}')
    remark = cut(r'\egastatement{8.10.7}{注记}',r'\par\smallskip\Needspace')
    last = cut(r'% begin r1012',r'% end r1012')
    part = r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{2}
\markboth{第二卷}{Grauert 判别准则}
\noindent\textbf{第二卷　收缩与余法层的丰沛性}\par
\hypertarget{orig:II:183}{}
\src{\hyperlink{orig:II:183}{183}、\hyperlink{orig:II:184}{184}}
''' + first + r'''
\par\medskip\Needspace{9\baselineskip}
\noindent\textbf{原证及所提的问题}\par
\src{\hyperlink{orig:II:184}{184}、\hyperlink{orig:II:185}{185}、\hyperlink{orig:II:186}{186}、\hyperlink{orig:II:187}{187}、\hyperlink{orig:II:188}{188}、\hyperlink{orig:II:189}{189}}
''' + middle + remark + r'''
\par\smallskip\noindent\textit{本校样略去原反例的补算及此前的特例，续录本次补证。}
''' + last
    part = part.replace(r'\hyperlink{para:2:',r'\hyperlink{sample:II:')
    return re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
        lambda m:m[0]+r'\hypertarget{sample:II:'+(m[1] or m[2])+r'}{}\ignorespaces',part)
