"""Volume II: digitization notice, opening and the affine construction."""
import re

from delta import apply

def revise(book):
    return apply(book,'r46')

def reader(book):
    start=book.index('% BEGIN text/ch2.tex')
    stop=book.index(r'\subsection{在 \texorpdfstring{$S$}{S} 之上仿射的预概形上的拟凝聚层}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r46:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[01]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r'\let\cleardoublepage\clearpage'+'\n'+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r46:2:')+'\n'
