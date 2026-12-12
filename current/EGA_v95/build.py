from pathlib import Path
import hashlib,re
D=Path(__file__).resolve().parent
def documents():
    old=(D.parent/'EGA_v94/single.tex').read_bytes()
    if hashlib.sha256(old).hexdigest()!='6ea1c89bf07e687d2008d940a05ab1c3d7e4d90d1687bbd12d8c63e15e5404ba':
        raise ValueError('第94版底稿摘要不符')
    text=old.decode()
    unit=(D/'section6.tex').read_text().strip()+'\n\n'
    a,b='% BEGIN chapters/ch0_s6.tex\n','% END chapters/ch0_s6.tex'
    assert text.count(a)==text.count(b)==1
    book=text.split(a)[0]+a+unit+b+text.split(b)[1]
    edits=[('第九十四版中文译校合订本','第九十五版中文译校合订本'),
           ('第一卷第0章第4至5节回校','第一卷第0章第6节回校'),
           ('第九十四版（第0章第4至5节回校）','第九十五版（第0章第6节回校）'),
           ('第九十四版据第一卷','第九十五版据第一卷原印第54至60页回校第0章第6节“平坦性”，并对读第二卷清单一所改的（6.6.2）和（6.7.1）。初刊证明、作者改文及译者说明分别标出。保留由（6.7.6）直接跳至（6.7.8）的原编号。另据第四章原印第289至302页订正第21.10小节把余维1循环误限于正循环的译文。另核第一卷书目全部22项和本节在两种索引及原目录中的条目。\n\n第九十四版据第一卷'),
           ('本轮核至第一卷第0章（5.5.5）证明末。下一处为第一卷文件第53页、原印第54页下部，第6节“平坦性”节题、（6.0）及原注。','本轮核至第一卷第0章（6.7.8）末。下一处为第一卷文件第59页、原印第60页下部，第7节“进制环”节题、7.1“可容许环”和（7.1.1）。'),
           ('（6.4.1，d））得到。','（6.4.1，d）得到。')]
    for n in ['6.0','6.4.1','6.1.1','6.2','6.7.8','6.7.1']:
        key='&0，'+n+r'\\'
        assert book.count(key)==(2 if n=='6.7.1' else 1)
        book=book.replace(key,'&0，\\hyperlink{'+('heading' if n=='6.2' else 'para')+':0:'+n+'}{'+n+r'}\\')
    for x,y in edits:
        if book.count(x)!=1: raise ValueError(x)
        book=book.replace(x,y)
    left=book.index(r'\subsection{正余维1循环的逆像与直像}')
    right=book.index(r'\subsection{正则局部环的析因性}',left)
    ch=book[left:right]
    assert ch.count('正余维1循环')==26
    ch=ch.replace('正余维1循环','余维1循环')
    ch=ch.replace(r'\egas{21.10.13}{命题}',r'\renewcommand{\newscope}{IV-21-prop}\egas{21.10.13}{命题}\renewcommand{\newscope}{IV-21}')
    book=book[:left]+ch+book[right:]
    for version in ['第五十八版续译','第六十版续译','第六十一版']:
        book='\n'.join(l.replace('正余维1循环','余维1循环') if version in l else l for l in book.split('\n'))
    pre=text.split('% END preamble.tex')[0]
    bib=book.split('% BEGIN bibliography.tex')[1].split('% END bibliography.tex')[0]
    excerpt=re.sub(r'\\hyperlink\{para:0:([1-5]\.[^}]+)\}\{([^}]+)\}',r'\2',unit)
    small=pre+r'''\hypersetup{pdftitle={代数几何基础：平坦性},pdfsubject={第九十五版，第一卷第0章第6节及第一卷参考文献}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{-1}
\chapter{预备知识}
\setcounter{section}{5}
'''+excerpt+'\\clearpage\n'+bib+'\\end{document}\n'
    cycles=pre+r'''\hypersetup{pdftitle={余维1循环的逆像与直像},pdfsubject={第九十五版，第四章第四分册第21.10小节}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\renewcommand{\newscope}{IV-21}
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究}
\setcounter{section}{21}
\setcounter{subsection}{9}
\src{第四分册，289—302}
'''+ch+'\\end{document}\n'
    return {'cycles.tex':cycles,'flat.tex':small,'single.tex':book}
if __name__=='__main__':
    for name,content in documents().items(): (D/name).write_text(content)
