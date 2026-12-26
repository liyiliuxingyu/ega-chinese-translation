"""第二卷（3.1.10）与（3.1.11）零次代数和齐次谱的射影性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1258')


def reader(book):
    a = book.index('\\egapar{3.1.9}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egapar{3.1.12}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{3}\setcounter{subsection}{1}
\markboth{第二卷}{零次代数和齐次谱的射影性}
\hypertarget{orig:II:52}{}
\src{\hyperlink{orig:II:52}{52}}
""" + body + '\n'
