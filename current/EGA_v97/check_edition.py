"""Verify edition 97 from a checkout. Use --record after a complete build."""
from pathlib import Path
from hashlib import sha256
import fitz, re, json, sys, build
from collections import Counter
HERE=build.D
def expect(x,why):
    if not x: raise ValueError(why)
def digest(p): return sha256((HERE/p).read_bytes()).hexdigest()
def logs(doc):
    ps=[]
    for i in range(1,4):
        data=(HERE/'build'/f'{doc}.pass{i}.txt').read_text(errors='replace')
        expect(not re.search('Fatal error|Undefined control sequence|Emergency stop|LaTeX Error',data),doc)
        ps.append(int(re.search(r'Output written on .*?\((\d+) pages?',data)[1]))
    expect(ps[1]==ps[2],'page counts')
    log=(HERE/'build'/(doc+'.log')).read_text(errors='replace')
    for term in ['Overfull','Missing character','undefined references','undefined on input',
                 'multiply defined','Label(s) may have changed','Rerun to get','Fatal error']:
        expect(term not in log,term)
    return {'pages_by_pass':ps,'overfull':0,'missing_glyph':0,'unresolved_reference':0,
            'underfull_hbox':log.count(r'Underfull \hbox'),'underfull_vbox':log.count(r'Underfull \vbox'),
            'font_warnings':log.count('LaTeX Font Warning:'),
            'font_substitution_max_pt':re.findall(r'up to ([0-9.]+)pt have occurred',log)}


for f,s in build.documents().items():
    expect((HERE/f).read_text()==s,f)
unit=(HERE/'single.tex').read_text().split('% BEGIN chapters/ch0_s7_1.tex')[1].split('% END chapters/ch0_s7_8.tex')[0]
part=(HERE/'section7b.tex').read_text()
expect(part.count(r'\transnote{')==9 and part.count('作者后出勘误')==1,'annotations')
for token in (r'c_i a_j',r'B_1=B_2/\frJ^2B_2',r'生成 $B_0$-模',r'A\{(S_1S_2)^{-1}\}',r"\xrightarrow{\sim}A\{S_1^{-1}\}\{S_2'{}^{-1}\}",r'\rho^{U,S}=\rho^{U,T}\circ\rho^{T,S}',r'\frJ^{i+k+1}N\subset\frJ^{i+1}',r'\mathfrak H^{2n}'):
    expect(token in part,token)
expect((HERE/'intro.tex').read_text().count(r'\item ')==10,'chapter summary')
proj=(HERE/'projection.tex').read_text()
expect(proj.count(r'\overline{\{')==7 and proj.count(r'\transnote{')==2,'cycle closures')
ch=(HERE/'cycles.tex').read_text().split(r'\subsection{余维1循环的逆像与直像}')[1]
pages={}
for i,pp in enumerate([[60,'60–61']+[61]*4+[62]*8,['62–63',63,63,63,'63–64',64,'64–65',65,65,65,'65–66',66],[66,66,67,67,'67–68',68,68],[68,'68–69',69,69,69],
                       ['69–70',70,70,'70–71','71–72'],
                       [72]*3+[73]*6+['73–74']+[74]*4+['74–75']+[75]*3,
                       ['75–76']+[76]*4+['76–77',77,77],
                       [77,'77–78',78]],1):
    for j,p in enumerate(pp,1):
        pages[f'7.{i}.{j}']=str(p)
        if i==3 and j==2:pages['7.3.2.1']='66'
expect(list(pages)==re.findall(r'\\ega(?:par|statement)\{(.*?)\}',unit) and len(pages)==73,'paragraphs')
expect([unit.count(t) for t in ['\\origfootnote{','\\transnote{','作者后出勘误','译者补证']]==[0,18,5,1],'notes')
expect(unit.count('\\arrow[r]')==6 and unit.count('\\arrow[d]')==3,'arrows')
expect(ch.count('\\arrow[')==15 and ch.count('^{l_j}')==5 and '^{,l_j}' not in ch,'IV')
tags=re.findall(r'\\tag\{([^}]+)\}',ch)
expect(len(tags)==20 and tags[-2:]==['21.10.18.1','21.10.19.1'],'tags')
summary={}
record='--record' in sys.argv
where={}
for k,f in [('adic','adic'),('cycles','cycles'),('main','single')]:
    doc=fitz.open(HERE/(k+'.pdf'))
    names=doc.resolve_names()
    def dest(s):return names[s]['page']+1
    def text(i):return ''.join(doc[i-1].get_text().split())
    r=summary[k]=dict(pages=len(doc),tex_sha256=digest(f+'.tex'),pdf_sha256=digest(k+'.pdf'))
    if k!='cycles':
        loc={n:dest('para:0:'+n) for n in pages}
        where[k]=loc
        start,end=loc['7.1.1'],loc['7.8.3']
        for n,p in loc.items():expect(p==dest('entry:0:'+n) and '（'+n+'）' in text(p),n)
        for i in range(1,9):expect(dest('heading:0:7.'+str(i))==loc[f'7.{i}.1'],'heading '+str(i))
        while '待续' not in text(end):
            end+=1
            expect(end<=loc['7.8.3']+1,'proof end')
        body=''.join(text(p) for p in range(start,end+1))
        expect(body.count('作者后出勘误')==5 and '译者补证' in body and '唯一包含' in body,'notes')
        refs=[]
        for i in range(start,end+1):
            for a in doc[i-1].get_links():
                t=a.get('nameddest')
                expect(t in names and a['page']+1==dest(t)>0,t)
                refs.append(t)
        want=Counter(re.findall(r'\\hyperlink\{([^}]+)\}',unit))
        if k=='adic':want=Counter({k:v for k,v in want.items() if k.startswith('para:0:7.')})
        expect(not(want-Counter(refs)),want-Counter(refs))
        expect(sum(t.startswith('Hfootnote.') for t in refs)>=22,'notes')
        intro=next(p for level,t,p in doc.get_toc() if level==1 and '概形的语言' in t)
        introend=intro if '跳过这一节' in text(intro) else intro+1
        introtext=''.join(text(j) for j in range(intro,introend+1))
        expect('本章提要' in introtext and '跳过这一节' in introtext,'intro')
        expect({'cite.b1','cite.b9'}<={a.get('nameddest') for j in range(intro,introend+1) for a in doc[j-1].get_links()},'citations')
        r.update(section7=[start,end],section7_5_8=[loc['7.5.1'],end],intro=[intro,introend],verified_links_on_pages=len(refs),bib=[dest('cite.b1'),dest('cite.b22')])
        expect(all(dest('cite.b'+str(i))>=1 for i in range(1,23)), 'bibliography')
        if k=='main':
            ids=[]
            for j in range(dest('cite.b22')+1,dest('cite.b22')+14):
                for a in doc[j-1].get_links():
                    t=a.get('nameddest','')
                    if t.startswith('para:0:7.') and t[7:] in pages:
                        expect(dest(t)==1+a['page'],t)
                        ids.append(t)
            expect(len(ids)==24,ids)
            r['index_links']=len(ids)
    if k!='adic':
        a=next(p for level,t,p in doc.get_toc() if t.startswith('21.10 余维1循环'))
        b=len(doc) if k=='cycles' else dest('new:IV-21:21.10.19')+1
        while '所引（21.10.13）' not in text(b):
            b-=1
            expect(b>=a,'proof end IV')
        block=''.join(text(j) for j in range(a,b+1))
        expect(all('('+n+')' in block for n in tags),[n for n in tags if '('+n+')' not in block])
        expect(all(t in block for t in ['唯一的既约准素分解','原印第298页','说明与自同态','单位理想不称为准素理想']),'IV corrections')
        expect('各因子的秩之和' in block and '所引（21.10.13）' in block,'projection')
        r.update(cycles=[a,b],projection=[dest('new:IV-21:21.10.18'),b],lemmas=[dest('new:IV-21:21.10.17.'+t) for t in ('3','7')],tags=tags)
    if record or '--logs' in sys.argv:
        r['xelatex']=logs(f)
    doc.close()
num=['# 第一卷第0章第7节逐条起页','','文件页从1计。含（7.3.2.1）。共73条，前39条沿用第96版定位，本版接校34条。跨页证明计至末行。','','| 条号 | 原印页段 | 法文文件起页 | 单行本 | 合订本 |','|---|---:|---:|---:|---:|']
for n,p in pages.items():
    a=int(p.split('–')[0])-1
    x,y=where['adic'][n],where['main'][n]
    num.append(f'| {n} | {p} | [{a}](../../archive_20261121/03_sources/EGAI.pdf#page={a}) | [{x}](adic.pdf#page={x}) | [{y}](main.pdf#page={y}) |')
num='\n'.join(num)+'\n'
if record:
    (HERE/'NUMBERING.md').write_text(num)
    (HERE/'CHECKS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
else:
    expect(num==(HERE/'NUMBERING.md').read_text(),'numbering')
    prior=json.loads((HERE/'CHECKS.json').read_text())
    for k,r in summary.items():
        for key,value in r.items():
            if key not in ('pdf_sha256','xelatex'):expect(prior[k][key]==value,(k,key))
print(json.dumps(summary,ensure_ascii=False,indent=2))
