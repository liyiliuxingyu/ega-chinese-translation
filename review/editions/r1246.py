"""第二卷（8.8.4）与（8.8.5）典范态射的固有性与射影性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1246')


def reader(book):
    a = book.index('\\egastatement{8.8.4}{推论}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egastatement{8.8.6}{命题}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{8}\setcounter{subsection}{8}
\markboth{第二卷}{典范态射的固有性与射影性}
\hypertarget{orig:II:179}{}
\src{\hyperlink{orig:II:179}{179}、\hyperlink{orig:II:180}{180}、\hyperlink{orig:II:181}{181}}
""" + body + '\n'
