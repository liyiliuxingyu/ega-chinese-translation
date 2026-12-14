"""IV 21.14.4. Four remarks and updated bibliography notes."""
from delta import apply

def revise(book):
    return apply(book,'r117')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-14d-body.tex'))
    body=book[i:book.index(r'\par\medskip',i)]+r'\endgroup'
    assert body.count(r'\origfootnote{')==1 and body.count(r'\egas{21.14.4}')==1
    start=book.index(r'\hypertarget{orig:IV4:333}{}',book.index('% BEGIN section21-backmatter-a-body.tex'))
    bib=book[start:book.index('% END section21-backmatter-a-body.tex',start)]
    assert bib.count(r'\hypertarget{iv4:bib:')==4
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{Ramanujam--Samuel 定理的附注}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in [328,329,333])+r"""}\par
\hypertarget{orig:IV4:328}{}
\subsection*{21.14\quad Ramanujam--Samuel 定理（续）}
""" + body.replace(r'\hyperref[eq:IV:21.13.9.1]{21.13.9.1}',r'21.13.9.1')+r"""
\par\bigskip\Needspace{17\baselineskip}
""" + bib.replace(r'\egasection{参考书目（续）}',r'\subsection*{参考书目（续）}')
