"""纤维上各性质的可构造性"""
from delta import apply
import re


def revise(book):
    return apply(book,'r297')


def reader(book):
    i=book.index(r'\egas{17.7.11}')
    body=book[i:book.index(r'\subsection{由纤维判定光滑性与非分歧性}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r297:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.7\.11(?:\.1)?)\}',lambda m:r'\hyperlink{r297:'+m[1]+'}',body)
    for word in ('2° 设','3° 现设'):
        assert body.count(word)==1
        body=body.replace(word,r'\clearpage '+word)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{纤维上各性质的可构造性}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(76,79))+r"""}\par
\hypertarget{orig:IV4:76}{}

""" + body
