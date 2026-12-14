"""EGA I, chapter 0, 1.0–1.3. The reader adds the cited entry and notation index."""
import re
from delta import apply

def revise(book):
    return apply(book,'r38')

def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'
    start=book.index('% BEGIN chapters/ch0_s1.tex')
    src=part(r'\renewcommand{\B}{\mathfrak B}'+'\n'+r'\setcounter{chapter}{-1}',r'\subsection{乘法子集的变换}')
    if r'\hypertarget{orig:I:11}{}' not in src:
        src=src.replace(r'\chapter{预备知识}',r'\chapter{预备知识}\hypertarget{orig:I:11}{}')
    src+=r"""
\Needspace{13\baselineskip}
\section*{（1.2.6）所引条文}
\src{17}
"""+part(r'\egapar{1.5.1}',r'\egapar{1.5.2}',start)
    idx=book.index(r'\chapter*{第一卷原著记号索引}')
    src+=r"""
\Needspace{16\baselineskip}
\section*{第一卷记号索引（节选）}
"""+part(r'\begingroup\small',r'$\rho_A^{T,S},\rho_M^{T,S}',idx)+r"""
\end{longtable}
\endgroup
"""
    # The standalone link filter cannot infer chapter 0 destinations from egapar.
    # Add reader-only aliases, leaving the book's established targets intact.
    def alias(m):
        return m[0]+r'\hypertarget{r38:0:'+m[1]+'}{}'
    src=re.sub(r'\\egapar\{([0-9.]+)\}',alias,src)
    return src.replace(r'\hyperlink{para:0:',r'\hyperlink{r38:0:')
