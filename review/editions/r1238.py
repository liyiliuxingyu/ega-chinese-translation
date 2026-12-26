"""第二卷（3.4.3，ii）与（8.14.11）高次消失的统一界。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1238')


def reader(book):
    a = book.index('\\egastatement{3.4.1}{命题}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egastatement{3.4.7}{注记}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{3}\setcounter{subsection}{4}
\markboth{第二卷}{高次消失的统一界}
\hypertarget{orig:II:59}{}
\src{\hyperlink{orig:II:59}{59}、\hyperlink{orig:II:60}{60}}
""" + body + '\n'
