from pathlib import Path
import hashlib,re
D=Path(__file__).resolve().parent
def documents():
    old=(D.parent/'EGA_v96/single.tex').read_bytes()
    if hashlib.sha256(old).hexdigest()!='8f89a86222f9419c544a11bfed3a31798ed7f9040b204cdb760eba20f813e461':
        raise ValueError('第96版底稿摘要不符')
    text=old.decode()
    book=text
    for a,b,file in [('% BEGIN chapters/ch0_s7_5.tex\n','% END chapters/ch0_s7_8.tex','section7b.tex'),
                     ('% BEGIN text/ch1.tex\n','% END chapters/ch1_intro.tex','intro.tex'),
                     ('\\egas{21.10.18}{命题}',r'\subsection{正则局部环的析因性}','projection.tex')]:
        assert book.count(a)==book.count(b)==1
        unit=(D/file).read_text().strip()
        before=book.split(a)[0]
        after=book.split(b)[1]
        if file=='section7b.tex':
            assert unit.endswith(b)
            book=before+a+unit+after
        elif file=='intro.tex':book=before+a+unit+'\n\n\n'+b+after
        else:
            assert unit.startswith(a)
            book=before+unit+'\n\n'+b+after
    edits=[('第九十六版中文译校合订本','第九十七版中文译校合订本'),
           ('第0章第7.1至7.4小节回校','第0章第7节末及第一章卷首回校'),
           ('第九十六版（','第九十七版（'),
           ('第九十六版据第一卷','第九十七版据第一卷原印第69至79页回校第0章第7节后四小节及第一章提要、导言。恢复（7.5.5）的原印生成元并附译注，订正（7.6.8）的同构方向。另据第四章原印第301至302页回校投影公式及推论。\\par\n\n第九十六版据第一卷'),
           ('本轮核至第一卷第0章（7.4.5）证明末。下一处为第一卷文件第68页、原印第69页下部，7.5“限制形式幂级数环”及（7.5.1）。','本轮核至第一卷第一章提要及导言末。下一处为第一卷文件第79页、原印第80页，第1节“仿射概形”、1.1“环的素谱”及（1.1.1）。'),
           ('查阅时须与正文条目核对。原印第217页','查阅时须与正文条目核对。原索引中两处（0，7.6.14）所指的记号实际定义于（0，\\hyperlink{para:0:7.6.15}{7.6.15}）。原印第217页')]
    for x,y in edits:
        assert book.count(x)==(2 if x.startswith('第0章') else 1),(x,book.count(x))
        book=book.replace(x,y)
    def link(t):
        return '&0，\\hyperlink{para:0:'+t[1]+'}{'+t[1]+'}'
    book,n=re.subn(r'&0，(7\.[5-8]\.\d+)',link,book)
    assert n==11,n
    pre=text.split('% END preamble.tex')[0]
    ch=book[book.index(r'\subsection{余维1循环的逆像与直像}'):book.index(r'\subsection{正则局部环的析因性}')]
    cycles=pre+r'''\hypersetup{pdftitle={余维1循环的逆像与直像},pdfsubject={第九十七版，第四章第四分册第21.10小节}}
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
    bib=book.split('% BEGIN bibliography.tex')[1].split('% END bibliography.tex')[0]
    unit=book.split('% BEGIN chapters/ch0_s7_1.tex')[1].split('% END chapters/ch0_s7_8.tex')[0]
    excerpt=re.sub(r'\\hyperlink\{(?:para:0:[1-6]\.[^}]+|errIII:3)\}\{([^}]+)\}',r'\1',unit)
    small=pre.replace('UTF8,a4paper','UTF8,a4paper,openany').replace('and chapter opening','with bibliography on the next available page')+r'''\hypersetup{pdftitle={代数几何基础：进制环与第一章导言},pdfsubject={第九十七版，第一卷第0章第7节、第一章提要和导言、参考文献}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{-1}
\chapter{预备知识}
\setcounter{section}{6}
'''+excerpt+(D/'intro.tex').read_text().replace('itemsep=0.1em','nosep')+'\\clearpage\n'+bib+'\\end{document}\n'
    return {'cycles.tex':cycles,'adic.tex':small,'single.tex':book}
if __name__=='__main__':
    for name,content in documents().items(): (D/name).write_text(content)
