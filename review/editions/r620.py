"""IV.3, 11.7.1 to 11.7.5."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r620')


def reader(book):
    a = book.index('% begin r620')
    body = book[a:book.index('% end r620', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r620:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{6}
\markboth{第四章第三分册}{平坦性下降的五个反例}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r620:four:') + '\n'
