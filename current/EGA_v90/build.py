"""Deterministically assemble edition 90 using the two frozen edition 89 sources."""
from pathlib import Path
from hashlib import sha256
import re
import Afix, B01notes, Introfix

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / 'EGA_v89'
OLD = {'single.tex':'f81efa78f4114454aef9dc4b85472a98e96c3df0d269a7da7629752075174cd2',
       'section21.tex':'8c101cd43a64c3a787cdc11bc9d736c780ca414885bf0ed508c7278231634c8c'}
PARTS = ['A.tex','B01.tex','B19.tex','B30.tex','B45.tex']

def prior(name):
    raw=(PREV/name).read_bytes()
    if sha256(raw).hexdigest()!=OLD[name]:
        raise ValueError('Wrong v89 input '+name)
    return raw.decode('utf-8')

def one(s,old,new):
    if s.count(old)!=1:
        raise ValueError('Expected one match: '+old[:90])
    return s.replace(old,new)

def framed(name):
    return '% BEGIN '+name+'\n'+(HERE/name).read_text(encoding='utf-8').strip()+'\n% END '+name+'\n'

def replace_span(s,start,stop,new):
    if s.count(start)!=1 or s.count(stop)!=1:
        raise ValueError('Ambiguous block '+start)
    a=s.index(start)
    b=s.index(stop,a)
    return s[:a]+new+s[b:]

def errata():
    return '\n'.join(framed(x) for x in PARTS) + '\\endgroup\n'

def index_check(s):
    a=s.index(r'\egap{21.4.3}')
    b=s.index(r'\egap{21.4.4}',a)
    part=s[a:b]
    if part.count(r'\mathcal M_X^{*f}')!=4:
        raise ValueError('IV 21.4.3: unexpected notation count')
    s=s[:a]+part.replace(r'\mathcal M_X^{*f}',r'\mathscr M_f^{**}')+s[b:]
    s=one(s,r'此处先照录原索引；它与第86版正文所用 $\mathcal M_X^{*f}$ 的记法不同，须结合原条及勘误复核后再作订正。',
          r'核对原印第266页，定义、限制同态和两个商式都与原索引一致。旧译作 $\mathcal M_X^{*f}$，本版四处均恢复原印记号。作者清单三未改此条。')
    s=one(s,'依据正文仿射包络定义暂读为','依据原印第304页仿射包络的定义及（21.12.1.1）暂读为')
    return s

def raynaud(s):
    s=index_check(s)
    # The same passage occurs in each of the previous stand-alone sources.
    a=s.index(r'\egas{21.4.9}')
    b=s.index(r'\subsection',s.index(r'\egas{21.4.13}',a))
    u=s[a:b]
    for old,new in (
        (r'f_1=f|_{Y_1}', r'f_1=f_{(Y_1)}'),
        (r'此外，因为 \(\operatorname{depth}(\OO_{Y,y})>1\)',r'此外，因为 \(\operatorname{depth}(\OO_{Y,y})\ge1\)'),
        (r'（\(0_{\rm I}\)，17.3.3）',r'（0，17.3.3）'),
        (r'\operatorname{div}(t_x^n)',r"\operatorname{div}((t'_x)^n)"),
        (r'其中 \(t_x\) 是',r"其中 \(t'_x\) 是"),
        (r'\(X_\eta\) 此时整，',r'\(X_\eta\) 此时整，\transnote{原证此步有疑。题设对余维一处的纤维所作假设未必适用于泛纤维。见本册末清单三B第53项（21.4.13）原证后的反例和译者补证。}')):
        u=one(u,old,new)
    return s[:a]+u+s[b:]

def text():
    s=Introfix.apply(prior('single.tex'))
    s=B01notes.apply(Afix.apply(s))
    s=raynaud(s)
    a=s.index(r'\egapar{5.2.5}',s.index(r'\egastatement{5.2.4}{推论}',s.index(r'\chapter{凝聚层的上同调研究}')))
    b=s.index(r'\egapar{5.2.6}',a)
    if '（II，5.5.4）' not in s[a:b] or '射影情形' not in s[a:b]:
        raise ValueError('III 5.2.5')
    s=s[:a]+framed('III-5-2-5.tex')+s[b:]
    a=s.index(r'\noindent\textbf{文献信息}',s.index('% BEGIN copyright.tex'))
    b=s.index(r'\noindent\textbf{法文版权声明照录}',a)
    if b >= s.index('% END copyright.tex',a): raise ValueError('I digital leaf')
    s=s[:a]+framed('digital-leaf-I.tex')+'\n\\medskip\n'+s[b:]
    a=s.index('% BEGIN frontmatter.tex')
    b=s.index('% END frontmatter.tex\n',a)+len('% END frontmatter.tex\n')
    s=s[:a].replace('第八十九版','第九十版')+framed('frontmatter.tex')+s[b:]
    s=one(s,r'\head{第四卷勘误清单三：与第0章§§16--23已译部分有关的选译}',
           r'\head{历史选译：清单三中有关第0章的条目}'+'\n'+
           r'\NewNote{以下保留前版分次译校及原有链接。完整清单已按原序排在第四章第四分册原目录之后。此处为旧稿记录，不另计入翻译进度。}')
    return replace_span(s,'% BEGIN remaining-v89.tex\n','% END remaining-v89.tex\n',errata()).replace('% END remaining-v89.tex\n','')

def section():
    s=one(raynaud(prior('section21.tex')),'中文译校第八十九版','中文译校第九十版')
    return one(s,r'\end{document}',errata()+r'\end{document}')

def separate():
    pre=prior('section21.tex').split(r'\hypersetup{pdftitle=')[0]
    return pre + r'''\hypersetup{pdftitle={代数几何基础　第四卷勘误与增补（清单三）}}
\begin{document}
\mainmatter
\setcounter{chapter}{4}
''' + errata() + '\\end{document}\n'

def documents():
    return {'errata.tex':separate(),'section21.tex':section(),'single.tex':text()}

if __name__=='__main__':
    for name,data in documents().items():
        (HERE/name).write_text(data,encoding='utf-8')
