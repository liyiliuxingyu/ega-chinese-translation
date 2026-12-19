"""EGA V-H, hyperplanes and the incidence scheme."""
from delta import apply


def revise(book):
    return apply(book,'r619')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch088.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("\\egasection{§2\\quad 泛超平面截面",a)
    body=book[a:b].strip()
    assert body.count(r'\begin{tikzcd}')==1
    assert body.count(r'\tag{')==2
    assert body.count(r'\hypertarget{leaf:VH:F:')==5

    body+='\n'+r'\par\endgroup'
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
