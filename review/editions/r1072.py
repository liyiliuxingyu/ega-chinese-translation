"""增广的二次型及推论十的局部推广。"""
from delta import apply
import re


def revise(book):
    return apply(book, 'r1072')


def reader(book):
    a = book.index('% begin r590')
    s = book[a:book.index('% end r590', a)].strip()
    s = s.replace('法稿第 104 至 111 页，第 25 号稿第 150 至 157 页，英译合订稿第 68 页删文说明起至第 73 页第 17 节标题前',
                  '法稿第 104 至 107 页，第 25 号稿第 150 至 153 页，英译合订稿第 68 页删文说明起至第 71 页删文结束处')
    numbers = re.findall(r'\\egas\{([\d.]+)\}', s)
    if numbers != ['8', '8.1', '9', '10'] or s.count(r'\ednote{') != 1:
        raise ValueError('推论十与引理八之一的次序及英译者注均须核验')
    s = re.sub(r'\\egas\{([\d.]+)\}\{[^{}]+\}',
               lambda m: m[0] + r'\hypertarget{r1072:row:' + m[1] + '}{}', s)
    for n in numbers:
        s = s.replace(r'\hyperlink{new:V-S:' + n + '}', r'\hyperlink{r1072:row:' + n + '}')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-S}
\markboth{第五章奇异零点笔记}{增广与二次奇点}
""" + s + '\n' + r'\endgroup' + '\n'
