"""Volume I archive leaf, original title and copyright leaves, introduction."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r30')


def reader(book):
    def block(start, end):
        i = book.index(start)
        return book[i:book.index(end, i)]
    leaf = block('% BEGIN copyright.tex', '% END copyright.tex')
    cover = block(r'\noindent\textbf{原扉页与版权页的出版信息。}', '% END colophon.tex')
    intro = block('% BEGIN chapters/introduction.tex', '% END chapters/introduction.tex')
    # The standalone extract omits the bibliography. Keep its printed references.
    intro = re.sub(r'\\cite\{b(\d+)\}', r'[\1]', intro)
    return (r"""\let\cleardoublepage\clearpage
""" + leaf.replace(r'\chapter{',r'\chapter*{',1) + r"""
\clearpage
\markboth{第一卷原扉页与版权页}{第一卷原扉页与版权页}
""" + cover + intro)
