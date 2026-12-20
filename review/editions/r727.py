"""EGA V-H, sections through a prescribed point (9.3)."""
from delta import apply


def revise(book):
    return apply(book,'r727')


def reader(book):
    a=book.index("% DOT_IMPORT 14 9.3_校订续译_工程",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% DOT_IMPORT 15 9.4至10.1_校订续译_工程",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
