"""EGA IV, part 4. Keep literal index entries distinct from editorial pointers."""
from delta import apply

def revise(book):
    return apply(book, 'r04')

def reader(book):
    i=book.index('% BEGIN section21-backmatter-index-body.tex')
    j=book.index('% END section21-backmatter-index-body.tex',i)
    return (r"""\setcounter{chapter}{4}
\markboth{第四章\quad 第四分册}{记号索引}
\def\IVIndexStandalone{}
""" + book[i:j])
