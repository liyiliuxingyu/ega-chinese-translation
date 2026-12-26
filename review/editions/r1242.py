"""第二卷（8.7.5）至（8.7.7）顶点的逆像与到爆破的典范态射。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1242')


def reader(book):
    a = book.index('\\egastatement{8.7.5}{推论}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\subsection{丰沛层与收缩}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{8}\setcounter{subsection}{7}
\markboth{第二卷}{顶点与到爆破的典范态射}
\hypertarget{orig:II:176}{}
\src{\hyperlink{orig:II:176}{176}、\hyperlink{orig:II:177}{177}}
""" + body + '\n'
