"""第二卷（2.8.8）移次比较同态的逐次判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1230')


def reader(book):
    a = book.index('\\egastatement{2.8.8}{命题}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egapar{2.8.12}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{2}\setcounter{subsection}{8}
\markboth{第二卷}{分次环同态与扭转层}
\hypertarget{orig:II:44}{}
\src{\hyperlink{orig:II:44}{44}、\hyperlink{orig:II:45}{45}}
""" + body + '\n'
