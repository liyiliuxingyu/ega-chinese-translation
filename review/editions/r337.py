"""平展坐标、可分闭点与稠密光滑开集"""
from delta import apply
import re


def revise(book):
    return apply(book,'r337')


def reader(book):
    i=book.index(r'\egas{17.15.8}')
    body=book[i:book.index(r'\egas{17.15.14}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r337:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.15\.(?:[89]|1[0-3]))\}',lambda m:r'\hyperlink{r337:'+m[1]+'}',body)
    # Keep the three remarks together and start the two generic statements on a new page.
    for n in ('10','12'):
        mark=r'\egas{17.15.'+n+'}'
        assert body.count(mark)==1
        body=body.replace(mark, r'\newpage'+mark)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{平展坐标、可分闭点与稠密光滑开集}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(101,105))+r"""}\par
\hypertarget{orig:IV4:101}{}

""" + body
