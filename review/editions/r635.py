"""EGA V-H, irreducibility and connectedness, 3.1 to 3.3."""
from delta import apply


def revise(book):
    return apply(book,'r635')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch091.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch091.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==4
    key='% END continuations/v18_first_preface.tex'
    a=book.index(key)+len(key)
    b=book.index('% BEGIN continuations/v18_batch088.tex',a)
    alt=book[a:b].strip()
    assert alt.count(r'\hypertarget{leaf:VH:F:153}{}')==1
    where=body.index(r'\egasection{')
    body=body[:where]+alt+'\n\n'+body[where:]


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
