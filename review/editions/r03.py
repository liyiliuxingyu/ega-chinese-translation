"""Author's addenda in EGA II, pp. 217–221."""
from delta import apply

def revise(book):
    return apply(book, 'r03')

def reader(book):
    i = book.index('% II 原印 217，文件 214')
    j = book.index('\n',book.index(r'\erritem{3.2.9}',i))
    return (r"""\markboth{勘误与增补}{第一章增补}
\section*{勘误与增补（清单一节选）}
\begin{description}[style=standard,leftmargin=2em]
""" + book[i:j])
