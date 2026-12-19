"""光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画"""
from delta import apply
import re


def revise(book):
    return apply(book,'r329')


def reader(book):
    i=book.index(r'\subsection{光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画}')
    body=book[i:book.index(r'\subsection{底为域的预概形}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r329:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.14\.[1-3])\}',lambda m:r'\hyperlink{r329:'+m[1]+'}',body)
    body=body.replace(r'\subsection{光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画}\label{toc:iv4:29}',r'\subsection*{17.14\quad 光滑态射、非分歧态射与平展态射的\\局部刻画及无穷小刻画}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{局部刻画及无穷小刻画}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(98,100))+r"""}\par
\hypertarget{orig:IV4:98}{}

""" + body
