"""IV.4 front matter and 16.1. Normal invariants of an immersion."""
from delta import apply
import re


def revise(book):
    return apply(book,'r185')


def reader(book):
    i=book.index(r'\head{第四章第四分册}',book.index('% BEGIN section16-body.tex'))
    body=book[i:book.index('% 原印第9页，至此结束',i)]
    assert body.count(r'\egas{')==9 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==2
    body=re.sub(r'\\ega(?:p\{(16\.1\.\d+)\}|s\{(16\.1\.\d+)\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r185:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.1\.\d+)\}',lambda m:r'\hyperlink{r185:'+m[1]+'}',body)
    nav=r'\noindent{\small 第四章第四分册原印页码\quad '+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(5,10))+r'}\par'
    body=body.replace(r'\head{第四章第四分册}',r'\section*{第四章第四分册}'+'\n'+nav)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{浸入的法向不变量}
\raggedbottom
""" + body
