"""IV 21.1–21.3.5, including the end of the proof on p. 265."""
import re
from delta import apply

def revise(book):
    return apply(book,'r50')

def reader(book):
    i=book.index(r'\section{除子}\label{toc:iv4:63}',book.index('% BEGIN section21-body.tex'))
    body=book[i:book.index(r'\egas{21.3.6}{注}',i)]
    assert len(body)<32000 and body.count(r'\label{eq:IV-21:')==35
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r50:'+(m[2] or m[3])+'}{}',body)
    return r"""\setcounter{chapter}{4}
\setcounter{section}{20}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{除子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad \hyperlink{orig:IV4:255}{255}\enspace \hyperlink{orig:IV4:256}{256}\enspace \hyperlink{orig:IV4:257}{257}\enspace \hyperlink{orig:IV4:258}{258}\enspace \hyperlink{orig:IV4:259}{259}\enspace \hyperlink{orig:IV4:260}{260}\enspace \hyperlink{orig:IV4:261}{261}\enspace \hyperlink{orig:IV4:262}{262}\enspace \hyperlink{orig:IV4:263}{263}\enspace \hyperlink{orig:IV4:264}{264}\enspace \hyperlink{orig:IV4:265}{265}}\par
""" + body.replace(r'\hyperlink{new:IV-21:',r'\hyperlink{r50:')
