"""Chapter III, 2.3.2 through 2.3.8, and four related passages."""
import re
from delta import apply


def revise(book):
    return apply(book,'r115')


def reader(book):
    a=book.index(r'\hypertarget{orig:III.1:104}{}')
    b=book.index('% ---- END c3_s02b.tex ----',a)
    body=book[a:b].strip()
    assert body.count(r'\egastatement{')==8
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r115:3:'+m[1]+'}{}',body)
    body+=r'\subsection*{相关引文与校记}'
    for n in ['II:8.1.4','II:8.8.3','II:8.14.11','III:7.9.14']:
        start=book.index(r'\hypertarget{note:'+n+'}{}')
        text=book[start:book.index('\n',start)]
        if n=='II:8.8.3':
            text=text.split('于是')[0]
        body+='\n'+r'\par\medskip\noindent\textbf{'+n.replace(':','，')+r'}\quad '+text+'\n'
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{2}
\setcounter{subsection}{3}
\markboth{第三章　凝聚层的上同调研究}{射影态射的上同调研究}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r115:3:')+'\n'
