"""第二卷（2.7.3，ii）检验高次消失所需的最少移次数。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1226')


def reader(book):
    a = book.index('\\egapar{2.7.2}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egastatement{2.7.5}{定理}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{2}\setcounter{subsection}{7}
\markboth{第二卷}{分次模的高次消失}
\hypertarget{orig:II:39}{}
\src{\hyperlink{orig:II:39}{39}、\hyperlink{orig:II:40}{40}}
""" + body + '\n'
