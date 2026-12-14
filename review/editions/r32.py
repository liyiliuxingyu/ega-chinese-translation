"""List III B 1–8, including the historical text of the withdrawn proposition."""
from delta import apply
import re

def revise(book):
    return apply(book,'r32')

def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'
    def header(s):
        return '\n'+r'\section*{'+s+'}\n'
    defs=part(r'\newcommand{\Corr}[2]',r'\noindent{\small\textbf{译者说明。}')
    src=r"""\setcounter{chapter}{0}
\renewcommand{\newscope}{0-IV}
\markboth{清单三 B 第1至8项}{初印与作者改文}
\head{勘误与增补（清单三）}
\src{第四章第四分册，347}
\subsection*{B）正文的修改（第1至8项）}
"""+defs+part('% BEGIN B01.tex',r'\Corr{9}')+header('第三卷第一分册，原印第26页')
    src+=part(r'\egapar{11.1.6}',r'\egapar{11.1.7}')
    src+=r'\setcounter{chapter}{3}'+'\n'+header('第三章，原印第119、137页')
    src+=part(r'\noindent\textbf{作者后出删文',r'\egastatement{3.4.2}{定理}')
    i=book.index(r'\egastatement{4.4.9}{推论}',book.index('% BEGIN text/ch3_01_05.tex'))
    src+=book[i:book.index(r'\egastatement{4.4.10}',i)]
    src+=header('第三章第二分册，原印第76页')
    src+=r'\renewcommand{\newscope}{III-7}'+'\n'+r'\egas{7.8.10}{注记（节选）}'+'\n'
    i=book.index('（ii）将在第五章看到',book.index(r'\egas{7.8.10}'))
    src+=book[i:book.index('\n',i)]+'\n'
    src+=r'\setcounter{chapter}{0}\renewcommand{\newscope}{0-IV}'+'\n'+header('第四章第一分册，原印第23、25、39页')
    for start,stop in [(r'\egap{16.1.4}',r'\egas{16.1.5}'),(r'\egas{16.1.9}',r'\egap{16.1.10}'),
                       (r'\egas{16.5.11}',r'\egap{16.5.13}')]:
        src+=part(start,stop)
    src+=header('第四章第一分册，原印第85至86页')
    src+=part(r'\egas{19.3.12}', '% END continuations/iv0_19_23.tex')
    return re.sub(r'\\hyperlink\{ErrIV:([567])\}',r'\\hyperlink{err3b:\1}',src)
