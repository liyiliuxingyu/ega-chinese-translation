"""Chapter III, 5.1 and 5.2. Existence for coherent sheaves."""
import re
from delta import apply


def revise(book):
    return apply(book,'r87')


def reader(book):
    start=book.index(r'\section{凝聚代数层的一个存在性定理}\hypertarget{heading:3:5}')
    stop=book.index(r'% ---- END c3_s05a.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r87:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:(?:[012]:|3:(?!5\.))[\d.]+\}\{([\d.]+)\}',r'\1',body)
    body=body.replace(r'\hyperlink{errata:III:5.2.5}{清单三 A}', '清单三 A')
    assert body.count(r'\egastatement{')==11 and body.count(r'\egapar{')==4
    assert body.count(r'\tag{')==6
    return r"""\setcounter{chapter}{3}
\setcounter{section}{4}
\markboth{第三章\quad 凝聚层的上同调研究}{凝聚代数层的一个存在性定理}
\raggedbottom
\hypertarget{orig:III.1:149}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r87:3:')+'\n'
