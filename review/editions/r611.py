"""EGA IV.1, contents and page audit."""
from delta import apply


def revise(book):
    return apply(book,'r611')


def reader(book):
    a=book.index("\\head{第四卷第一分册原目录}")
    b=book.index("% END backmatter/v28_iv1_toc.tex",a)
    body=book[a:b].strip()
    assert body.count(' & ')==162
    assert body.count(r'\hypertarget{orig:IV.1:')==3
    assert body.count(r'\hyperlink{orig:IV.1:')==83

    body=body.replace('各节及小节的编号指向篇题。页码按原分册列出，指向对应原页的译文。','所列为原分册页码。篇题及原页的跳转请参见合订本或第四卷。')
    return r'\raggedbottom\let\cleardoublepage\clearpage'+'\n'+body+'\n'
