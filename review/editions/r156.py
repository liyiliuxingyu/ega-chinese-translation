"""Chapter II, 4.6.8 through 4.6.12. Relatively ample sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r156')


def reader(book):
    start=book.index(r'\egastatement{4.6.8}{命题}')
    stop=book.index(r'\egastatement{4.6.13}{命题}',start+1)
    body=r'\src{90--91}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r156:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r156:2:')+'\n'
