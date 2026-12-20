"""EGA V-H, construction from a transverse linear section."""
from delta import apply


def revise(book):
    return apply(book, 'r791')


def reader(book):
    a=book.index(r"% V21-INI-P06: French 75 bottom--76 top, idea and lemma.",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% END continuations/v21_section13_initial.tex",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
