"""IV 21.14.1 and 21.14.2. Ramanujam–Samuel and the inseparable case."""
from delta import apply

def revise(book):
    return apply(book,'r109')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-14a-body.tex'))
    body=book[i:book.index('% END section21-14b-body.tex',i)]
    assert body.count(r'\begin{proof}')==body.count(r'\end{proof}')==1
    assert body.count(r'\egas{21.14.')==2
    notes=book[book.index(r'\noindent\textbf{一、（\hyperlink{new:IV-21:21.14.1}{21.14.1}）'):book.index(r'\noindent\textbf{三、（21.14.3，ii）')]
    body=body.replace(r'\subsection{Ramanujam--Samuel 定理}',r'\subsection*{21.14\quad Ramanujam--Samuel 定理}')
    body=body.replace('本小节末','本选排稿末')+r"""
\par\medskip\Needspace{8\baselineskip}
\noindent\textbf{译者附记（节选）}\par
"""+notes
    for k,t in [('21.14.1','定理（Ramanujam--Samuel）'),('21.14.2','推论')]:
        tag=r'\egas{'+k+'}{'+t+'}'
        assert body.count(tag)==1
        body=body.replace(tag,tag+r'\hypertarget{r109:'+k+'}{}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{Ramanujam--Samuel 定理}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(323,326))+r"""}\par
\hypertarget{orig:IV4:323}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.14.',r'\hyperlink{r109:21.14.')
