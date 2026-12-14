"""I §8 with the single reference cited in this section."""
from delta import apply

def revise(book):
    return apply(book,'r26')

def reader(book):
    a=book.index('% BEGIN chapters/ch1_s8_1.tex')
    b=book.index('% END chapters/ch1_s8_3.tex',a)
    c=book.index(r'\bibitem[1]{b1}',book.index('% BEGIN bibliography.tex'))
    d=book.index(r'\bibitem[2]{b2}',c)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{7}
\markboth{第一章\quad 概形的语言}{Chevalley 概形}
\begin{center}
第一章\quad 原印第164至169页\quad 译校稿 R26\\
\small （8.1.1）至（8.3.2），附概形重构的译者补证及所引参考文献
\end{center}
""" + book[a:b] + r"""
\par\medskip\Needspace{7\baselineskip}
\section*{第一卷原著参考文献（节选）}
\begingroup
\small
\begin{list}{}{\leftmargin=2em\labelwidth=1.5em\labelsep=.5em}
""" + book[c:d] + r"""
\end{list}
\endgroup
"""
