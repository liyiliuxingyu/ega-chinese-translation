"""EGA IV.1, bibliography and index of notations."""
from delta import apply


def revise(book):
    return apply(book,'r603')


def reader(book):
    a=book.index("\\head{第四卷第一分册参考文献（续）}")
    b=book.index("\\section*{术语索引}",a)
    body=book[a:b].strip()
    assert body.count(r'\item[{[')==3
    assert body.count(' & ')==45
    assert body.count(r'\hypertarget{orig:IV.1:')==3

    return r'\raggedbottom\let\cleardoublepage\clearpage'+'\n'+body+'\n'
