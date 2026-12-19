"""Chapter II, 8.14.8 through 8.14.14. Periodic graded algebras and truncation."""
import re

from delta import apply


def revise(book):
    return apply(book,'r368')


def reader(book):
    start=book.index(r'\egastatement{8.14.8}{命题}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'% Reconstructed from uploaded EGAII.pdf',start+1)
    body=r'\src{200--203}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r368:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    body=re.sub(r'\\hyperlink\{heading:2:3(?:\.3)?\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{14}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{与分次模相伴的层的补充}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r368:2:')+'\n'
