"""形式光滑、形式非分歧与形式平展态射"""
from delta import apply
import re


def revise(book):
    return apply(book,'r257')


def reader(book):
    i=book.index(r'\section{光滑态射、非分歧（或净）态射、平展态射}')
    body=book[i:book.index(r'\subsection{一般微分性质}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r257:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.1\.[1-6])\}',lambda m:r'\hyperlink{r257:'+m[1]+'}',body)
    body=body.replace(r'\section{光滑态射、非分歧（或净）态射、平展态射}\label{toc:iv4:15}',r'\section*{第 17 节\quad 光滑态射、非分歧（或净）态射\\平展态射}')
    body=body.replace(r'\subsection{形式光滑态射、形式非分歧态射、形式平展态射}\label{toc:iv4:16}',r'\subsection*{17.1\quad 形式光滑态射、形式非分歧态射、形式平展态射}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{形式光滑、形式非分歧与形式平展态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(56,60))+r"""}\par
\hypertarget{orig:IV4:56}{}

""" + body
