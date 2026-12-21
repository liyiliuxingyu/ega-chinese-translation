"""第四章第二分册的原目录、记号与术语索引、续书目和原页定位。"""
from delta import apply


def revise(book):
    return apply(book, 'r984')


def reader(book):
    import re
    v = book.split('% BEGIN fascicle2-cover.tex', 1)[1].split('% END section7-body.tex', 1)[0]
    cover = v.split('% END fascicle2-cover.tex', 1)[0]
    main = v.split('% END fascicle2-cover.tex', 1)[1].split('% begin r566', 1)[0]
    tail = v.split('% begin r566', 1)[1]
    want = set(re.findall(r'\\hyperlink\{new:IV-\d+:([\d.]+)\}', tail))
    page = re.compile(r'\\hypertarget\{orig:IV\.2:(\d+)\}\{\}')
    def leaf(pos):
        return int(page.findall(main[:pos])[-1])
    heads = [(m[2], leaf(m.start()), m[1]) for m in re.finditer(
        r'(?m)^\\(?:sub)?section\{(.+?)\}\\hypertarget\{heading:IV:([\d.]+)\}\{\}', main)]
    ids = [(m[1], leaf(m.start())) for m in re.finditer(r'\\ega[ps]\{([\d.]+)\}', main)
           if m[1] in want]
    if len(heads) != 64 or len(ids) != len(want):
        raise ValueError('目录或索引所指条题数有变')
    x = [r'\let\cleardoublepage\clearpage', r'\raggedbottom', cover,
         r'\section*{译校附表\quad 节题与原页}',
         r'本校样中，原目录、记号索引和术语索引的链接指向两张定位表。书中相同的链接指向正文。',
         r'\begingroup\small\renewcommand{\arraystretch}{.93}',
         r'\begin{longtable}{@{}l p{.68\linewidth}r@{}}',
         r'\toprule 节次 & 正文标题 & 原印页\\\midrule\endhead']
    used = set()
    for num, p, title in heads:
        key = r'\hypertarget{orig:IV.2:%d}{}' % p if p not in used else ''
        used.add(p)
        x.append(key+r'\hypertarget{heading:IV:%s}{%s} & %s & %d\\' % (num,num,title,p))
    x.extend([r'\bottomrule\end{longtable}\endgroup', r'\clearpage',
              r'\section*{译校附表\quad 索引所引正文条号}',
              r'原索引中的节号 4.1 见前表。下表每项依次列条号和原印起页。',
              r'\par\medskip\noindent\small',
              r'\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lrlrlr@{}}',
              r'\toprule 条号 & 原印页 & 条号 & 原印页 & 条号 & 原印页\\\midrule'])
    n = (len(ids)+2)//3
    for j in range(n):
        cells = []
        for num,p in ids[j::n]:
            cells.extend([r'\hypertarget{new:IV-%s:%s}{%s}'%(num[0],num,num),str(p)])
        x.append(' & '.join(cells+['']*(6-len(cells)))+r'\\')
    x.extend([r'\bottomrule\end{tabular*}\par\normalsize',tail])
    return '\n'.join(x)+'\n'
