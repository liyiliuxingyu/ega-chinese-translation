"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1021')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:152}{152}、\hyperlink{orig:IV.1:153}{153}}')
    b=book.index(r'\egap{20.7.20}',a)
    t=book[a:b].strip().removesuffix(r'\Needspace{17\baselineskip}').rstrip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1021:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{完备化后连续左逆的存在性}
\hypertarget{orig:IV.1:152}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1021:0:')+'\n'
