from pathlib import Path
import hashlib,re
D=Path(__file__).resolve().parent
def documents():
    old=(D.parent/'EGA_v95/single.tex').read_bytes()
    if hashlib.sha256(old).hexdigest()!='e77aa1f33bfe2c1b07680312251fc962529cdbca3fb6dfbdbec13d5360f44fd9':
        raise ValueError('第95版底稿摘要不符')
    text=old.decode()
    unit=(D/'section7.tex').read_text().strip()
    a,b='% BEGIN chapters/ch0_s7_1.tex\n','% END chapters/ch0_s7_4.tex'
    assert text.count(a)==text.count(b)==1 and unit.endswith(b)
    book=text.split(a)[0]+a+unit+text.split(b)[1]
    edits=[('第九十五版中文译校合订本','第九十六版中文译校合订本'),
           ('第一卷第0章第6节回校','第一卷第0章第7.1至7.4小节回校'),
           ('第九十五版（第0章第6节回校）','第九十六版（第0章第7.1至7.4小节回校）'),
           ('第九十五版据第一卷','第九十六版据第一卷原印第60至69页回校第0章第7节“进制环”前四小节。对读清单一和清单二，分列（7.2.4）的原印证明、作者改文和译者补证，辨明（7.2.9）的两处下标改动。另据第四章原印第297至301页回校（21.10.17）的证明及两个引理。\\par\n\n第九十五版据第一卷'),
           ('本轮核至第一卷第0章（6.7.8）末。下一处为第一卷文件第59页、原印第60页下部，第7节“进制环”节题、7.1“可容许环”和（7.1.1）。','本轮核至第一卷第0章（7.4.5）证明末。下一处为第一卷文件第68页、原印第69页下部，7.5“限制形式幂级数环”及（7.5.1）。')]
    for x,y in edits:
        if book.count(x)!=1: raise ValueError(x)
        book=book.replace(x,y)
    def index_links(m):
        return re.sub(r'7\.[1-4]\.\d+',lambda t:'\\hyperlink{para:0:'+t[0]+'}{'+t[0]+'}',m[0])
    book,n=re.subn(r'&0，7\.[1-4]\.[^\n]+',index_links,book)
    assert n==10
    pre=text.split('% END preamble.tex')[0]
    left=book.index(r'\egas{21.10.17}{命题}')
    marker='这就完成了（21.10.17）的证明。\n\\end{proof}'
    right=book.index(marker,left)+len(marker)
    ch=(D/'length.tex').read_text().strip()
    assert ch.endswith(marker) and ch.count(r'\tag{21.10.17.')==8
    book=book[:left]+ch+book[right:]
    length=pre+r'''\hypersetup{pdftitle={有限局部自由态射下的除子直像与长度公式},pdfsubject={第四章第四分册，命题21.10.17及两引理}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\renewcommand{\newscope}{IV-21}
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究}
\setcounter{section}{21}
\setcounter{subsection}{9}
\subsection{余维1循环的逆像与直像}
\src{第四分册，297—301}
\noindent\textbf{选译范围}\quad 命题（21.10.17）及其证明，含引理（21.10.17.3）和（21.10.17.7）。
\par
'''+ch+'\n\\end{document}\n'
    bib=book.split('% BEGIN bibliography.tex')[1].split('% END bibliography.tex')[0]
    excerpt=re.sub(r'\\hyperlink\{(?:para:0:[1-6]\.[^}]+|errIII:3)\}\{([^}]+)\}',r'\1',unit)
    small=pre+r'''\hypersetup{pdftitle={代数几何基础：进制环},pdfsubject={第九十六版，第一卷第0章第7.1至7.4小节及第一卷参考文献}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{-1}
\chapter{预备知识}
\setcounter{section}{6}
'''+excerpt+'\n\\clearpage\n'+bib+'\\end{document}\n'
    return {'direct.tex':length,'adic.tex':small,'single.tex':book}
if __name__=='__main__':
    for name,content in documents().items(): (D/name).write_text(content)
