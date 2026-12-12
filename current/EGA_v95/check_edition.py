"""Verify edition 95 from a checkout. Use --record after a complete build."""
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
unit=(HERE/'section6.tex').read_text()
cn=(HERE/'cycles.tex').read_text()
pages={'6.0':'54–55'}
for n,pp in enumerate([[55]*4,['55–56',56,56],[56,56,'56–57',57],[57]+[58]*4,[58]*2,['58–59']+[59]*3,[59,59,'59–60',60,60,60,None,60]],1):
    for j,p in enumerate(pp,1):
        if p: pages[f'6.{n}.{j}']=str(p)
expect(list(pages)==re.findall(r'\\egapar\{(.*?)\}',unit) and len(pages)==30,'paragraphs')
expect([unit.count(t) for t in ['\\origfootnote{','\\transnote{','作者后出勘误','作者后出增补']]==[1,4,1,1],'notes')
expect('正余维1循环' not in cn and cn.split('subsection{',1)[1].count('余维1循环')==26,'cycles')
expect(cn.count('\\arrow[')==15,'arrows')
tags=re.findall(r'\\tag\{([^}]+)\}',cn)
expect(len(tags)==20,'cycle tags')
summary={}
record='--record' in sys.argv
where={}
for k,f in [('flat','flat'),('cycles','cycles'),('main','single')]:
    doc=fitz.open(HERE/(k+'.pdf'))
    names=doc.resolve_names()
    def dest(s):return names[s]['page']+1
    def text(i):return ''.join(doc[i-1].get_text().split())
    r=summary[k]=dict(pages=len(doc),tex_sha256=digest(f+'.tex'),pdf_sha256=digest(k+'.pdf'))
    if k!='cycles':
        loc={n:dest('para:0:'+n) for n in pages}
        where[k]=loc
        start,end=loc['6.0'],loc['6.7.8']
        for n,p in loc.items():expect(p==dest('entry:0:'+n) and '（'+n+'）' in text(p),n)
        for i in range(1,8):expect(dest('heading:0:6.'+str(i))==loc[f'6.{i}.1'],'heading '+str(i))
        body=''.join(text(p) for p in range(start,end+1))
        expect('作者后出增补' in body and '作者后出勘误' in body and '原注' in body and '忠实平坦' in body,'notes')
        for n in ('6.2.2.1','6.7.6.1'):expect('('+n+')' in body,n)
        refs=[]
        for i in range(start,end+1):
            for a in doc[i-1].get_links():
                t=a.get('nameddest')
                expect(t in names and a['page']+1==dest(t)>0,t)
                refs.append(t)
        want=Counter(re.findall(r'\\hyperlink\{([^}]+)\}',unit))
        if k=='flat':want=Counter({k:v for k,v in want.items() if k.startswith(('para:0:6.','heading:0:6.'))})
        expect(Counter(t for t in refs if t.startswith(('para:','heading:')))==want,'link targets')
        expect('cite.b16' in refs and sum(t.startswith('Hfootnote.') for t in refs)==7,'footnotes')
        r.update(section6=[start,end],verified_links_on_pages=len(refs),bib=[dest('cite.b1'),dest('cite.b22')])
        expect(all(dest('cite.b'+str(i))>=1 for i in range(1,23)), 'bibliography')
        if k=='main':
            ids=[]
            for j in range(dest('cite.b22')+1,dest('cite.b22')+14):
                for a in doc[j-1].get_links():
                    t=a.get('nameddest','')
                    if t in ('heading:0:6.2','para:0:6.0','para:0:6.4.1','para:0:6.1.1','para:0:6.7.8','para:0:6.7.1'):
                        expect(dest(t)==1+a['page'],t)
                        ids.append(t)
            expect(len(ids)==7,ids)
            r['index_links']=len(ids)
    if k!='flat':
        a=next(p for _,title,p in doc.get_toc() if title.startswith('21.10 余维1循环'))
        b=dest('new:IV-21:21.10.19')
        block=''.join(text(j) for j in range(a,b+1))
        expect('正余维1循环' not in block and '余维1循环的逆像与直像' in block,'title')
        expect(all('('+n+')' in block for n in tags),[n for n in tags if '('+n+')' not in block])
        keys=[s for s in names if re.fullmatch(r'new:IV-21(?:-prop)?:21\.10\.[\d.]+',s)]
        expect(len(keys)==22 and all(a<=dest(s)<=b for s in keys),keys)
        r.update(cycles=[a,b],duplicate_13=[dest('new:IV-21:21.10.13'),dest('new:IV-21-prop:21.10.13')])
    if record or '--logs' in sys.argv:
        r['xelatex']=logs(f)
    doc.close()
num=['# 第一卷第0章第6节逐条起页','','文件页从1计。初刊在（6.7.6）之后直接印（6.7.8）。','','| 条号 | 原印页段 | 法文文件起页 | 单行本 | 合订本 |','|---|---:|---:|---:|---:|']
for n,p in pages.items():
    a=int(p.split('–')[0])-1
    x,y=where['flat'][n],where['main'][n]
    num.append(f'| {n} | {p} | [{a}](../../archive_20261121/03_sources/EGAI.pdf#page={a}) | [{x}](flat.pdf#page={x}) | [{y}](main.pdf#page={y}) |')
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
