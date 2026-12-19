"""EGA IV.4, addenda 30-32 and an extension of 10.4.14 (ii)."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r609')


def reader(book):
    a=book.index(r'\Corr{30}{IV，')
    body=book[a:book.index(r'\Corr{33}{IV，',a)].strip()
    assert body.count(r'\begin{tikzcd}')==2
    assert body.count(r'\OrigPage{')==4
    head=book[book.index(r'\newcommand{\OrigPage}'):book.index(r'\noindent{\small\textbf{译者说明。}下列改动')]
    body=body.replace(r'\hyperlink{new:IV-10:10.4.12}{10.4.12}',r'\hyperlink{r609:t12}{10.4.12}')
    body=body.replace(r'\hyperlink{new:IV-10:10.4.13}{10.4.13}',r'\hyperlink{r609:t13}{10.4.13}')
    body=body.replace(r'\hyperlink{new:IV-10:10.4.14}{10.4.14}',r'\hyperlink{r609:t14}{10.4.14}')
    for i in ['12','13','14']:
        entry=r'\noindent\textbf{'+('注' if i=='14' else '推论')+r'（\hyperlink{r609:t'+i+'}{10.4.'+i+'}）}'
        assert body.count(entry)==1
        label='注' if i=='14' else '推论'
        body=body.replace(entry,r'\noindent\hypertarget{r609:t'+i+r'}{}\textbf{'+label+'（10.4.'+i+'）}')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\markboth{第四章第四分册}{勘误与增补}
\noindent{\small 第四章第四分册原印 353 至 355 页。第 30、32 项兼收前后页的衔接段。}\par
\begingroup
""" + head + body + '\n\\endgroup\n'
