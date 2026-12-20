"""EGA V-H, ramification on the first excess stratum."""
from delta import apply


def revise(book):
    return apply(book, 'r779')


def reader(book):
    a=book.index(r"% BEGIN continuations/v20_section12_families.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"至于第10节，其中所研究的情形",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
