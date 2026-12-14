"""EGA I, chapter 0, 3.5–3.8. Include the corresponding original index entries."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r45')


def reader(book):
    i = book.index(r'\subsection{预层的逆像}\hypertarget{heading:0:3.5}')
    body = book[i:book.index('% END chapters/ch0_s3.tex', i)].strip()
    prefix = r"""\setcounter{chapter}{0}
\markboth{第 0 章\quad 预备知识}{层的补充知识}
\raggedbottom
\renewcommand{\B}{\mathfrak B}
\setcounter{section}{3}
\setcounter{subsection}{4}
\hypertarget{orig:I:30}{}
"""
    # Preserve chapter 0 paragraph links in the standalone reader.
    def entries(name, size):
        start = book.index('% BEGIN '+name+'.tex')
        block = book[start:book.index('% END '+name+'.tex',start)]
        rows = []
        for row in block.splitlines():
            if row.startswith(r'\multicolumn'):
                heading = row
            if '&' in row and re.search(r'para:0:3\.[5678]\.', row):
                if heading not in rows:
                    rows.append(heading)
                rows.append(row)
        assert len([s for s in rows if '&' in s])==size
        return (block[block.index(r'\begingroup\small'):block.index(r'\multicolumn')]
                + '\n'.join(rows) + '\n\\end{longtable}\n\\endgroup\n')
    body += r"""
\Needspace{17\baselineskip}
\section*{第一卷记号索引（节选）}
\noindent\textbf{译注。}第三行合引至（\hyperlink{para:0:3.5.5}{3.5.5}）。逆像的记号见（\hyperlink{para:0:3.5.3}{3.5.3}），态射的逆像和 $\sigma_{\F}$ 见（\hyperlink{para:0:3.5.4}{3.5.4}）。
""" + entries('notation_index',3)
    body += r"""
\Needspace{16\baselineskip}
\section*{第一卷术语索引（节选）}
""" + entries('terminology_index',9)
    body = re.sub(r'\\egapar\{([0-9.]+)\}',r'\g<0>\\hypertarget{r45:0:\1}{}',body)
    return prefix+body.replace(r'\hyperlink{para:0:',r'\hyperlink{r45:0:')+'\n'
