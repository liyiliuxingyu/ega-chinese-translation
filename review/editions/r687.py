"""EGA V-H, the projectivized normal bundle and its incidence morphism."""
from delta import apply


def revise(book):
    return apply(book,'r687')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch104.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch104.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\tag{')>=3 and body.count(r'\begin{tikzcd}')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
