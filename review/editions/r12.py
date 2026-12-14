"""I §5. Includes the relevant errata from II and III in the standalone proof."""
from delta import apply
from pathlib import Path
import re

def revise(book):
    return apply(book,'r12')

def reader(book):
    def entry(key):
        i=book.index(key)
        return book[i:book.index('\n',i)]+'\n'
    a=book.index('% BEGIN chapters/ch1_s5_1.tex')
    b=book.index('% END chapters/ch1_s5_5.tex',a)
    body=book[a:b]
    a=book.index(r'\errIII{7}在（I，')
    b=book.index(r'\errIII{11}',a)
    err=book[a:b]
    # In this booklet the four local targets are made by the errata macro.
    body=re.sub(r'\\hyperlink\{errIII:(7|8|9|10)\}',r'\\errlink{\1}',body)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{4}
\markboth{第一章\quad 概形的语言}{约化预概形与分离条件}
\newcommand{\errlink}[2]{\hyperlink{errIII:#1}{#2}}
\begin{center}
第一章\quad 原印第127至140页\quad 译校稿 R12\\
\small （5.1.1）至（5.5.13），附相关作者勘误与增补
\end{center}
""" + body + r"""
\clearpage
\markboth{勘误与增补}{清单一、二（节选）}
\section*{勘误与增补（节选）}
\subsection*{清单一\quad 第二卷第221页}
\begin{description}
""" + entry(r'\item[（I，5.3.5）]') + r"""
\end{description}
\subsection*{清单二 A\quad 排印错误}
\noindent 第三卷第二分册，累计第217页
""" + entry(r'\newcommand{\typo}') + entry(r'\typo{I，5.1.4}') + entry(r'\typo{I，5.3.13}') + r"""
\subsection*{清单二 B\quad 正文修改}
\noindent 第三卷第二分册，累计第219至220页
""" + entry(r'\newcommand{\errIII}') + err
