"""Verify edition 96 from a checkout. Use --record after a complete build."""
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
unit=(HERE/'section7.tex').read_text()
ch=(HERE/'length.tex').read_text()
pages={}
for i,pp in enumerate([[60,'60–61']+[61]*4+[62]*8,['62–63',63,63,63,'63–64',64,'64–65',65,65,65,'65–66',66],[66,66,67,67,'67–68',68,68],[68,'68–69',69,69,69]],1):
    for j,p in enumerate(pp,1):
        pages[f'7.{i}.{j}']=str(p)
        if i==3 and j==2:pages['7.3.2.1']='66'
expect(list(pages)==re.findall(r'\\ega(?:par|statement)\{(.*?)\}',unit) and len(pages)==39,'paragraphs')
expect([unit.count(t) for t in ['\\origfootnote{','\\transnote{','作者后出勘误','译者补证']]==[0,9,4,1],'notes')
expect(unit.count('\\arrow[r]')==6 and unit.count('\\arrow[d]')==3,'arrows')
expect(ch.count('\\arrow[r')==8 and ch.count('\\arrow[d')==3 and ch.count('^{l_j}')==5 and '^{,l_j}' not in ch,'IV')
tags=re.findall(r'\\tag\{([^}]+)\}',ch)
expect(tags==['21.10.17.'+str(i) for i in (1,2,4,5,6,8,9,10)],'tags')
summary={}
record='--record' in sys.argv
where={}
for k,f in [('adic','adic'),('direct','direct'),('main','single')]:
    doc=fitz.open(HERE/(k+'.pdf'))
    names=doc.resolve_names()
    def dest(s):return names[s]['page']+1
    def text(i):return ''.join(doc[i-1].get_text().split())
    r=summary[k]=dict(pages=len(doc),tex_sha256=digest(f+'.tex'),pdf_sha256=digest(k+'.pdf'))
    if k!='direct':
        loc={n:dest('para:0:'+n) for n in pages}
        where[k]=loc
        start,end=loc['7.1.1'],loc['7.4.5']
        for n,p in loc.items():expect(p==dest('entry:0:'+n) and '（'+n+'）' in text(p),n)
        for i in range(1,5):expect(dest('heading:0:7.'+str(i))==loc[f'7.{i}.1'],'heading '+str(i))
        while '即得结论。' not in text(end).split('（7.4.5）')[-1]:
            end+=1
            expect(end<=loc['7.4.5']+1,'proof end')
        body=''.join(text(p) for p in range(start,end+1))
        expect(body.count('作者后出勘误')==4 and '译者补证' in body and '唯一包含' in body,'notes')
        refs=[]
        for i in range(start,end+1):
            for a in doc[i-1].get_links():
                t=a.get('nameddest')
                expect(t in names and a['page']+1==dest(t)>0,t)
                refs.append(t)
        want=Counter(re.findall(r'\\hyperlink\{([^}]+)\}',unit))
        if k=='adic':want=Counter({k:v for k,v in want.items() if k.startswith('para:0:7.')})
        expect(not(want-Counter(refs)),want-Counter(refs))
        expect(sum(t.startswith('Hfootnote.') for t in refs)>=12,'notes')
        r.update(section7_1_4=[start,end],verified_links_on_pages=len(refs),bib=[dest('cite.b1'),dest('cite.b22')])
        expect(all(dest('cite.b'+str(i))>=1 for i in range(1,23)), 'bibliography')
        if k=='main':
            ids=[]
            for j in range(dest('cite.b22')+1,dest('cite.b22')+14):
                for a in doc[j-1].get_links():
                    t=a.get('nameddest','')
                    if t.startswith('para:0:7.') and t[7:] in pages:
                        expect(dest(t)==1+a['page'],t)
                        ids.append(t)
            expect(len(ids)==12,ids)
            r['index_links']=len(ids)
    if k!='adic':
        a=dest('new:IV-21:21.10.17')
        b=len(doc) if k=='direct' else dest('new:IV-21:21.10.18')
        while '这就完成了（21.10.17）的证明' not in text(b):
            b-=1
            expect(b>=a,'proof end IV')
        block=''.join(text(j) for j in range(a,b+1))
        expect(all('('+n+')' in block for n in tags),[n for n in tags if '('+n+')' not in block])
        expect(all(t in block for t in ['唯一的既约准素分解','原印第298页','说明与自同态','单位理想不称为准素理想']),'IV corrections')
        r.update(length=[a,b],lemmas=[dest('new:IV-21:21.10.17.'+t) for t in ('3','7')],tags=tags)
    if record or '--logs' in sys.argv:
        r['xelatex']=logs(f)
    doc.close()
num=['# 第一卷第0章第7.1至7.4小节逐条起页','','文件页从1计。含（7.3.2.1）。共39条，跨页证明计至末行。','','| 条号 | 原印页段 | 法文文件起页 | 单行本 | 合订本 |','|---|---:|---:|---:|---:|']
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
