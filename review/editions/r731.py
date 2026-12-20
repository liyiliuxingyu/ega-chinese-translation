"""EGA V-H, fragments 9.4 and 9.5, pencils of sections (10.1)."""
from delta import apply


def revise(book):
    return apply(book, 'r731')


def reader(book):
    a=book.index(r"% DOT_IMPORT 15 9.4至10.1_校订续译_工程",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% DOT_IMPORT 16 10.2_校订续译_工程",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
