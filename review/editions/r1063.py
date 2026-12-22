"""EGA V-H. Manuscript joins through the opening of section 11. The index of geometric regularity, depth at a closed point, and the conormal sequence."""
from delta import apply


def revise(book):
    return apply(book, 'r1063')


def reader(book):
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    def extract(name, left, right):
        begin = book.index('% BEGIN continuations/' + name + '.tex')
        end = book.index('% END continuations/' + name + '.tex', begin)
        src = book[begin:end]
        a = src.index(left)
        b = src.index(right, a)
        defs = [s for s in src[:a].splitlines() if s.startswith(r'\def')]
        return '\n'.join([r'\begingroup', *defs, src[a:b], r'\par\endgroup'])
    def part(number, left, right):
        return extract('v18_batch' + str(number).zfill(3), left, right)
    return '\n'.join([
        head,
        r'\subsection*{相伴素循环与可分性}',
        r'\source{藏稿 24 第 14 面，法稿第 14 页及藏稿 25 第 16 面。以下分录（2.7）和（2.17）至（2.18）}',
        part(88, r'\egas{2.7}', r'\par\medskip\noindent\textbf{译者补证。作为闭子概形'),
        part(90, r'\egas{2.17}', r'\subsection*{译者补证与反例'),
        r'\clearpage\subsection*{几何性质与连通条件}',
        r'\source{法稿第 19 页及藏稿 25 第 21 面。另录（4.4）之后的说明}',
        part(92, r'\egas{4.3}', r'\subsection*{译者补证与反例}'),
        part(93, r'\egas{4.4}', r'\subsection*{译者补证与反例}'),
        r'\clearpage',
        r'\source{法稿第 24 页及藏稿 25 第 26 面。上部划去的文字和第 6 目开头}',
        part(95, r'\par\medskip\noindent\textbf{第 24 页顶部', r'\subsection*{译者补列的性质'),
        part(96, r'\egasection{§6', r'\subsection*{译者补证与反例}'),
        r'\clearpage\subsection*{余深度、余法模与奇异零点}',
        r'\source{法稿第 35 至 37 页，打字英稿第 43、44 面及两排印英本第 24、25 页。自（8.5）起录至奇异零点的判据前}',
        part(103, r'\egas{8.5}', r'\subsection*{译者补证}'),
        part(104, r'\subsection*{余法模', '若 $S=\\Spec k$，且 $H$ 是'),
        r'\clearpage',
        part(108, r'\source{', r'\subsection*{译者补证与反例}'),
        r'\clearpage\subsection*{二次分歧与 Grassmann 概形}',
        r'\source{法稿第 59、60 页及第 61 页前段。另校打字英稿第 72 面与两排印英本第 41 页}',
        extract('v19_section10', r'\egas{10.4}', r'\subsection*{译者补证。划销命题'),
        extract('v19_section11', '我们既然经常要用到', r'\subsection*{译者补证与订正}'),
    ])
