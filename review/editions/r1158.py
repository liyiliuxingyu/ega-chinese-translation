"""第四章（7.5.4，i）可分代数扩张之上的有限剩余域扩张。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1158')


def reader(book):
    start = book.index('\\egas{7.5.3}{例}')
    body = book[start:book.index("（iii）当性质 $\\mathbf R$ 满足 $(\\mathrm R'_{\\mathrm{I}})$、$(\\mathrm R_{\\mathrm{II}})$、$(\\mathrm R_{\\mathrm{III}})$、$(\\mathrm R_{\\mathrm{IV}})$，且", start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{剩余域的可分代数扩张}
""" + body + '\n'
