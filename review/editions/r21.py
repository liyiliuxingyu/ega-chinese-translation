"""I §1 and II addendum 1.8, including the corresponding first-volume index rows."""
import re
from delta import apply

def revise(book):
    return apply(book,'r21')

def reader(book):
    def part(first,stop):
        i=book.index(first)
        return book[i:book.index(stop,i)]
    def entry(key):
        i=book.index(key)
        return book[i:book.index('\n',i)]+'\n'
    body=part('% BEGIN chapters/ch1_s1_1.tex','% END chapters/ch1_s1_7.tex')
    err=part(r'\item[（I，1.2.1）]',r'\medskip\noindent 在（I，')
    assert err.count(r'\erritem{')==11
    intro=part('% BEGIN original_contents.tex','% END original_contents.tex')
    toc=[s for s in intro.splitlines() if re.match(r'^\\hyperlink\{heading:1:1(?:\.[1-7])?\}',s)]
    def index_rows(name):
        src=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        return [s for s in src.splitlines() if r'&I，\hyperlink{para:1:1.' in s]
    sym=index_rows('notation_index')
    terms=index_rows('terminology_index')
    assert (len(toc),len(sym),len(terms))==(8,9,7)
    def table(rows):
        return (r'\begin{longtable}{@{}p{.72\linewidth}r@{}}'+'\n'+
                '\n'.join(rows)+'\n'+r'\end{longtable}'+'\n')
    return r"""\setcounter{chapter}{1}
\setcounter{section}{0}
\markboth{第一章\quad 概形的语言}{仿射概形}
\begin{center}
第一章\quad 原印第80至97页\quad 译校稿 R21\\
\small （1.1.1）至（1.7.5），附作者增补 1.8、相关勘误及卷末索引条目
\end{center}
""" + body + r"""
\clearpage
\markboth{勘误与增补}{第一章补遗}
\section*{勘误与增补（节选）}
\subsection*{清单一\quad 第二卷原印第217至221页}
\begin{description}[style=standard,leftmargin=2em]
""" + err + r"""
\Needspace{9\baselineskip}
\subsection*{清单二 A\quad 第三卷第二分册累计第217页}
""" + entry(r'\newcommand{\typo}') + entry(r'\typo{I，1.1.15}') + entry(r'\typo{I，1.4.1}') + r"""
\clearpage
\markboth{第一卷索引与目录}{第一章第 1 节}
\section*{第一卷索引与目录（节选）}
\small
\subsection*{记号索引\quad 原印第218页}
""" + table(sym) + r"""
\subsection*{术语索引\quad 原印第219、220、223、224页}
""" + table(terms) + r"""
\Needspace{13\baselineskip}
\subsection*{原著目录\quad 原印第226页}
""" + table(toc)
