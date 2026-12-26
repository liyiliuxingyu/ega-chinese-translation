"""第二卷（6.5.4）由范数恢复特征系数的条件。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1266')


def reader(book):
    a = book.index('\\egapar{6.5.4}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egapar{6.5.5}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{6}\setcounter{subsection}{5}
\markboth{第二卷}{由范数恢复特征系数}
\hypertarget{orig:II:128}{}
\src{\hyperlink{orig:II:128}{128}、\hyperlink{orig:II:129}{129}}
""" + body + '\n'
