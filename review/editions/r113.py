"""IV 21.14.3. Smooth morphisms and the constructibility assumption."""
from delta import apply

def revise(book):
    return apply(book,'r113')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-14c-body.tex'))
    body=book[i:book.index('% END section21-14c-body.tex',i)]
    assert body.count(r'\begin{proof}')==body.count(r'\end{proof}')==1
    key=r'\egas{21.14.3}{命题}'
    assert body.count(key)==1
    j=book.index(r'\noindent\textbf{三、（',book.index('% BEGIN section21-14d-body.tex'))
    notes=book[j:book.index(r'\endgroup',j)]
    assert notes.count(r'\noindent\textbf{四、（')==1
    body=body.replace(key,key+r'\hypertarget{r113:21.14.3}{}')
    body=body.replace('本小节末','本选排稿末')+r"""
\par\medskip\Needspace{8\baselineskip}
\noindent\textbf{译者附记（节选）}\par
"""+notes
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{光滑态射与旁析因性}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(325,329))+r"""}\par
\hypertarget{orig:IV4:325}{}
\subsection*{21.14\quad Ramanujam--Samuel 定理（续）}
""" + body.replace(r'\hyperlink{new:IV-21:21.14.3}',r'\hyperlink{r113:21.14.3}')
