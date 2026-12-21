"""第三卷第二分册注记（7.7.9）第（iii）项的可表性补证。"""
from delta import apply


def revise(book):
    return apply(book, 'r940')


def reader(book):
    def part(first, after):
        i = book.index(first)
        return book[i:book.index(after, i+len(first))].strip() + '\n'
    core = part(r'\egas{7.7.8}{推论}\hypertarget{cov:3:7.7.8}',
                r'\egas{7.7.10}{命题')
    i = book.index(r'\hypertarget{r209:step5}{}')
    j = book.index('这就证明了命题，特别得到', i)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{固有态射与函子的可表性}
\noindent\hypertarget{orig:III.2:70}{}\textbf{第三卷第二分册第 70、71 页节录及译者补证}\par
\src{\hyperlink{orig:III.2:70}{70}、\hyperlink{orig:III.2:71}{71}}
""" + core + r"""
\clearpage\markboth{译者补证节录}{幂零加厚和忠实平坦下降}
\noindent\hypertarget{cov:3:7.4.6}{}\textbf{附录　（7.4.6）译者补证第五、六步}\par
以下保留该处的记号。应用于\hyperlink{proof:III.2:7.7.9:general}{上述补证}时，第四步的结论由上文第一步给出，
第六步中完备化的比较用上文第二步。当中的 $F^0,F^1$ 分别换作 $D^0,D^1$。\par\medskip\noindent
""" + book[i:j].strip() + '\n'
