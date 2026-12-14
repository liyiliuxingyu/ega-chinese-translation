"""Restore the printed contents. Link printed page numbers to actual headings."""
from pathlib import Path
import re
import csv
from delta import apply

START=r'\egasection{第四章（完）　概形与概形态射的局部研究}'
STOP='% BEGIN section21-backmatter-contents-body.tex'

def revise(book):
    book=apply(book,'r11')
    a=book.index(START)
    b=book.index(STOP,a)
    part=book[a:b]
    rows=list(csv.DictReader(Path(__file__).with_name('iv4-contents.csv').read_text('utf8').splitlines()))
    counter=iter(rows)
    def label(m):
        row=next(counter)
        if m[0]!=row['heading_tex']:
            raise ValueError((row['number'],m[0]))
        return m[0]+r'\label{'+row['anchor']+'}'
    part,n=re.subn(r'^\\(?:egasection|section|subsection)[\[{].*$',label,part,flags=re.M)
    if n!=len(rows) or n!=81:
        raise ValueError(n)
    return book[:a]+part+book[b:]

def reader(book):
    a=book.index(STOP)
    b=book.index('% END section21-backmatter-contents-body.tex',a)
    return r"""\setcounter{chapter}{4}
\markboth{第四章\quad 第四分册}{原目录}
"""+book[a:b]
