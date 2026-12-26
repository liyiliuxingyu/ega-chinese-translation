"""第二卷（8.13.4，ii）齐次化的饱和与生成判别。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1254')


def reader(book):
    a = book.index('\\egastatement{8.13.4}{注记}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\subsection{与分次 \\texorpdfstring{$\\SSS$}{S}-模相伴的层的补充}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{8}\setcounter{subsection}{13}
\markboth{第二卷}{齐次化的饱和与生成判别}
\hypertarget{orig:II:196}{}
\src{\hyperlink{orig:II:196}{196}、\hyperlink{orig:II:197}{197}}
""" + body + '\n'
