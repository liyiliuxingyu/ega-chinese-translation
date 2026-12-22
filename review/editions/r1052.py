"""命题（3.3）与推论（3.4）的原页对读。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1052')


def reader(book):
    a = book.index('% BEGIN continuations/v28_batch080.tex')
    b = book.index('% END continuations/v28_batch080.tex', a)
    body = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛篇}{关联除子的延拓}
""" + book[a:b]
    body = body.replace(r'\par\medskip\noindent\textbf{译者补证。}' + '\n先说明', r'\Needspace{7\baselineskip}\noindent\textbf{译者补证。}' + '\n先说明')
    body = body.replace(r'\begin{quote}', r'\Needspace{10\baselineskip}\begin{quote}')
    body = body.replace(r'\egas{3.4}', r'\Needspace{8\baselineskip}\egas{3.4}')
    body = body.replace(r'\hypertarget{note:VL:cone}',r'\Needspace{12\baselineskip}\hypertarget{note:VL:cone}')
    body = re.sub(r'\\egas\{([\d.]+)\}\{[^{}]*\}', lambda m: m[0] + r'\hypertarget{r1052:row:' + m[1] + '}{}', body)
    return re.sub(r'\\hyperlink\{new:V-L:(3\.[34])\}',r'\\hyperlink{r1052:row:\1}',body)
