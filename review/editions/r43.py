"""Compare IV 21.3.6 and 21.4.1–13 with Errata III B 53."""
from delta import apply

def revise(book):
    return apply(book,'r43')

def reader(book):
    def part(a,b):
        i=book.index(a, book.index('% BEGIN section21-3-body.tex'))
        return book[i:book.index(b,i)].strip()+'\n'
    body=part(r'\egas{21.3.6}{注}',r'% END section21-4-body.tex')
    assert len(body)<30000 and body.count('21.4.13')>=1
    body=body.replace(r'\subsection{除子的逆像}',r'\subsection*{21.4\quad 除子的逆像}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{除子的逆像}
\head{除子与可逆模}
\src{第四章第四分册，265至267，清单三 B 第53项，358至361}
\noindent 以下依插入位置排印增补。末附清单中的两条字形校记、反例及补证，增补正文只排一次。
""" + body + r"""
\section*{清单三 B 第53项校记}
\noindent\hypertarget{err3b:53}{}\textbf{清单原指示。}在（IV，21.4）第267页第23行之后加入下文。
\par\noindent\hypertarget{ray:primes}{}\textbf{第359页。}
""" + part('原印第359页本段依次作', '均按 $X$ 读。') + r"""均按 $X$ 读。
\par\noindent\textbf{第361页。}
""" + part('原印第361页在给出', r'这两处按 $X_\eta$ 读。') + r"""这两处按 $X_\eta$ 读。
\par\medskip
""" + part(r'\noindent\hypertarget{ray:proof}',r'\par\smallskip')
