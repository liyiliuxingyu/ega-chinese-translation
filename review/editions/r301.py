"""纤维判据、平展态射与开浸入"""
from delta import apply
import re


def revise(book):
    return apply(book,'r301')


def reader(book):
    i=book.index(r'\subsection{由纤维判定光滑性与非分歧性}')
    body=book[i:book.index(r'\subsection{一个预概形相对于另一预概形光滑时的相对维数}',i)]
    assert body.count(r'\egas{')==9 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r301:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.(?:8\.[1-3]|9\.[1-6]))\}',lambda m:r'\hyperlink{r301:'+m[1]+'}',body)
    body=body.replace(r'\subsection{由纤维判定光滑性与非分歧性}\label{toc:iv4:23}\hypertarget{orig:IV4:79}{}',r'\subsection*{17.8\quad 由纤维判定光滑性与非分歧性}')
    body=body.replace(r'\subsection{平展态射与开浸入}\label{toc:iv4:24}',r'\subsection*{17.9\quad 平展态射与开浸入}')
    for start in ('由于 $f$ 单射，',r'\egas{17.9.4}',r'可设 $z$ 属于'):
        assert body.count(start)==1
        body=body.replace(start,r'\clearpage '+start)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{纤维判据、平展态射与开浸入}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(79,82))+r"""}\par
\hypertarget{orig:IV4:79}{}

""" + body
