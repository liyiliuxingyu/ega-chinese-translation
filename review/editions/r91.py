"""Chapter III, 5.3 through 5.5. Existence and algebraization."""
import re
from delta import apply


def revise(book):
    return apply(book,'r91')


def reader(book):
    start=book.index(r'\subsection{存在性定理的证明：一般情形}\hypertarget{heading:3:5.3}')
    stop=book.index(r'% ---- END c3_s05b.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r91:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:(?:[012]:|3:(?!5\.[345]\.))[\d.]+\}\{([\d.]+)\}',r'\1',body)
    assert body.count(r'\egastatement{')==12 and body.count(r'\egapar{')==1
    return r"""\setcounter{chapter}{3}
\setcounter{section}{5}
\setcounter{subsection}{2}
\markboth{第三章\quad 凝聚层的上同调研究}{凝聚代数层的一个存在性定理}
\raggedbottom
\hypertarget{orig:III.1:154}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r91:3:')+'\n'
