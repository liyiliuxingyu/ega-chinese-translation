"""EGA V-H. The final joins in linear sections and projection, dimensions of degeneracy loci and the distinction between two pullback notations."""
from delta import apply


def revise(book):
    return apply(book, 'r1067')


def reader(book):
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')

    def extract(name, left, right=r'\subsection*{译者补证'):
        begin = book.index('% BEGIN continuations/' + name + '.tex')
        end = book.index('% END continuations/' + name + '.tex', begin)
        src = book[begin:end]
        a = src.index(left)
        b = src.index(right, a)
        defs = [s for s in src[:a].splitlines() if s.startswith(r'\def')]
        return '\n'.join([r'\begingroup', *defs, src[a:b], r'\par\endgroup'])

    return '\n'.join([
        head,
        r'\subsection*{线性子簇及其参数}',
        r'\source{两排印英本第 43 页。第 11 目末段}',
        extract('v19_section11', '这是由下面的事实得出的'),
        r'\clearpage\subsection*{线性截面与独立的超平面}',
        r'\source{两排印英本第 43、44 页。法稿第 66 页、藏稿 25 第 69 面。第 12 目开头至关于（2.12）的跨页句之前}',
        extract('v20_section12_opening', r'\noindent\textbf{记号补充。}'),
        extract('v20_section12_extensions', r'命题 \hyperlink{new:V-H:2.1}', r'陈述 \hyperlink{new:V-H:2.12}'),
        r'\Needspace{11\baselineskip}\subsection*{超额相交与过滤}',
        r'\source{法稿第 71 页、藏稿 25 第 73 面及两排印英本第 47 页。自奇异零点的定义至切丛的说明}',
        extract('v20_section12_degeneracy', r'再假设 $f\colon X\to P$ 非分歧，'),
        extract('v20_section12_families', r'另一方面，在 $\Grass^m$ 上方的', r'\hypertarget{leaf:VH:E:48}'),
        r'\Needspace{11\baselineskip}\subsection*{初等态射及指定点的线性截面}',
        r'\source{两排印英本第 51 页。第 13 目构造初等态射的末段及（13.3）证明前段}',
        extract('v21_section13_initial', '暂且承认这个引理。', r'\subsection*{法稿第 76 页'),
        extract('v21_section13_bertini', r'\hypertarget{leaf:VH:F:78}', r'\hypertarget{leaf:VH:E:52}'),
        r'\Needspace{11\baselineskip}\subsection*{注（13.4）的有限点集情形}',
        r'\source{两排印英本第 53 页。第 13 目注（13.4），c）}',
        extract('v21_section13_remarks', r'\par\medskip\noindent\hypertarget{note:VH:13:many}', r'\par\medskip\noindent d）'),
        r'\Needspace{15\baselineskip}\subsection*{扩展锥投影}',
        r'\source{法稿第 85 页、藏稿 25 第 87 面及两排印英本第 55 页。第 14 目的图及记号}',
        extract('v22_section14_geometry', r'我们要\hypertarget{leaf:VH:E:55}'),
        r'\Needspace{11\baselineskip}\subsection*{平坦性与普通奇点}',
        r'\source{法稿第 88 页、藏稿 25 第 90 面及两排印英本第 57 页。自（14.2）录至（14.4）}',
        extract('v22_section14_fibers', r'\egas{14.2}'),
        extract('v22_section14_differential', '锥投影还有更精细的性质', r'\egas{14.4}'),
        r'\Needspace{20\baselineskip}',
        extract('v22_section14_differential', r'\egas{14.4}', r'\hypertarget{leaf:VH:F:89}'),
    ])
