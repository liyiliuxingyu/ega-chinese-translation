"""Locate selected definitions and their applications in EGA I."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r36')


def reader(book):
    """Extract complete selected entries. All other entries remain in the book."""
    parts = [r"""\let\cleardoublepage\clearpage
\chapter*{第一卷术语及引文校样}
\noindent 本页以下选排原书中相互参照的条文。文献编号沿用第一卷书目。目录和索引的跳转须在合订本或第一卷中检查。
\renewcommand{\B}{\mathfrak B}
"""]
    sections = [
        (0, '2', '21', '2.1.3', '2.1.4'),
        (0, '3', '33', '3.6.1', '3.6.2'),
        (0, '5', '53', '5.5.1', '5.5.2'),
        (1, '3_4', '112、113', '3.4.4', '3.4.6'),
        (1, '6_3', '147', '6.3.10', None),
        (1, '6_4', '147、148', '6.4.1', '6.4.4'),
        (1, '7_3', '162', '7.3.5', '7.3.7'),
        (1, '10_10', '201、202', '10.10.2', '10.10.3'),
    ]
    for ch, sec, page, start, end in sections:
        key = f'chapters/ch{ch}_s{sec}.tex'
        body = book.split('% BEGIN '+key+'\n', 1)[1].split('% END '+key, 1)[0]
        def pos(no):
            if no is None:
                return len(body)
            return re.search(r'\\ega(?:par|statement)\{'+re.escape(no)+r'\}', body).start()
        parts += [r'\par\medskip\Needspace{7\baselineskip}\setcounter{chapter}{'+str(ch)+'}',
                  r'\noindent\textbf{第 '+('I' if ch else '0')+' 章}\n'+r'\src{'+page+'}',
                  body[pos(start):pos(end)].strip()]
    return '\n'.join(parts).replace(r'\cite{b21}', '[21]')+'\n'
