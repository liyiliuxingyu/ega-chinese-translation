"""EGA I, chapter 0, 5.1–5.3 and the relevant passages in errata lists I and II."""
import re
from delta import apply


def revise(book):
    return apply(book,'r48')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'
    def row(a):
        return part(a,'\n')
    body=r"""\setcounter{chapter}{0}
\setcounter{section}{4}
\markboth{第 0 章\quad 预备知识}{拟凝聚层与凝聚层}
\raggedbottom
\hypertarget{orig:I:44}{}
""" + part(r'\section{拟凝聚层与凝聚层}\hypertarget{heading:0:5}',r'\Needspace{7\baselineskip}')
    body+=r"""
\Needspace{16\baselineskip}
\renewcommand{\B}{\mathscr B}
\section*{勘误与增补（清单一，节选）}
\src{第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
""" + part(r'\item[（0，5.1.2）]',r'\item[（0，5.4.1）]')+r"""
\end{description}
\Needspace{14\baselineskip}
\section*{勘误与增补（清单二，节选）}
\src{第三卷第二分册，217、218}
\subsection*{A）排印错误}
""" + row(r'\newcommand{\typo}[2]') + row(r'\typo{$0_{\mathrm I}$，5.1.3}')+row(r'\typo{$0_{\mathrm I}$，5.3.9}')+r"""
\subsection*{B）正文的修改}
""" + row(r'\newcommand{\errIII}[1]')+row(r'\errIII{1}在（$0_{\mathrm I}$，5.1.3）').replace(r'\errIII{1}',r'\hypertarget{r48:errIII:1}{}\errIII{1}')
    body=body.replace(r'\hyperlink{errIII:1}',r'\hyperlink{r48:errIII:1}')
    assert body.count(r'\egapar{')==23
    body=re.sub(r'\\egapar\{([0-9.]+)\}',r'\g<0>\\hypertarget{r48:0:\1}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r48:0:')
