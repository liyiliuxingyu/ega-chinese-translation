"""第二卷（2.5.13）同态层比较中的有限表示条件。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1234')


def reader(book):
    a = book.index('\\egapar{2.5.12}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egapar{2.5.16}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{2}\setcounter{subsection}{5}
\markboth{第二卷}{相伴层的张量与同态}
\hypertarget{orig:II:34}{}
\src{\hyperlink{orig:II:34}{34}、\hyperlink{orig:II:35}{35}、\hyperlink{orig:II:36}{36}}
""" + body + '\n'
