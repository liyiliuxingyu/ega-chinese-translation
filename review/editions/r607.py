"""EGA IV.1, index of terminology."""
from delta import apply


def revise(book):
    return apply(book,'r607')


def reader(book):
    a=book.index("\\section*{术语索引}\\hypertarget{orig:IV.1:254}{}")
    b=book.index("% END backmatter/v28_iv1_index.tex",a)
    body=book[a:b].strip()
    assert body.count(' & ')==210
    assert body.count(r'\hypertarget{orig:IV.1:')==3
    body=r'\markboth{第四卷第一分册原索引}{术语索引}'+'\n'+body
    return r'\raggedbottom\let\cleardoublepage\clearpage'+'\n'+body+'\n'
