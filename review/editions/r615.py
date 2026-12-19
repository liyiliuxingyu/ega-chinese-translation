"""EGA V-H, title leaves, outline and draft notes."""
from delta import apply


def revise(book):
    return apply(book,'r615')


def reader(book):
    a=book.index("% BEGIN continuations/v18_first_preface.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_first_preface.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\item ')==16
    assert body.count(r'\hypertarget{leaf:VH:')==8
    assert body.count(r'\ednote{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
