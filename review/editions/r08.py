"""EGA IV, part 4. Terminological index, with separate editorial references."""
from delta import apply

def revise(book):
    return apply(book, 'r08')

def reader(book):
    i=book.index('% BEGIN section21-backmatter-terminology-body.tex')
    j=book.index('% END section21-backmatter-terminology-body.tex',i)
    return (r"""\setcounter{chapter}{4}
\markboth{第四章\quad 第四分册}{术语索引}
\def\IVTermsStandalone{}
""" + book[i:j])
