"""Audit v94. Rebuild metadata only with --record. Run on a clean checkout without --logs."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import argparse
import json
import re
import subprocess

import fitz
import build

HERE = build.HERE
ROOT = HERE.parents[1]
SRC = ROOT / 'archive_20261121/03_sources'
PRIOR = json.loads((HERE / 'VERIFIED_PREDECESSOR.json').read_text())
CORPUS = json.loads((HERE.parent / 'EGA_v90/CORPUS.json').read_text())
PAGES = {
    '4.1':[(35,36),36,(36,37),37,(37,38),38,(38,39)],
    '4.2':[39,(39,40),40,40,40,40],
    '4.3':[(40,41),41,41,(41,42),42,42],
    '4.4':[42,42,(42,43),43,43,(43,44),44,44],
    '5.1':[(44,45),45,45,45],
    '5.2':[45,(45,46),46,46,46,46,(46,47)],
    '5.3':[47]*7+[48]*5,
    '5.4':[(48,49),49,49,(49,50),50,(50,51),(51,52),52,52,(52,53)],
    '5.5':[53,53,53,54,54],
}
ENTRIES = {f'{s}.{i}':list(p) if isinstance(p,tuple) else [p]
           for s,seq in PAGES.items() for i,p in enumerate(seq,1)}
TAGS = ['4.2.2.1','4.2.2.2','4.2.3.1','4.3.2.1','4.3.3.1',
        '4.4.3.1','4.4.3.2','4.4.3.3',*[f'5.4.{n}.1' for n in (2,3,4,8,10)]]
ARROWS=[['r','d','d','r'],['rr','dr','dl'],['r','d','d','r'],['r','d','d','r'],['dd','dr','ur']]
SOURCE_NAMES=['EGAI.pdf','EGAII.pdf','EGAIII.2.pdf']
FILES={'ringed':'ringed.tex','main':'single.tex'}
INDEX={'记号':['4.1.5','4.1.6'],'术语':['4.1.5','4.1.4','4.1.7','5.1.1','5.3.7']}

def expect(value, detail):
    if not value:
        raise ValueError(detail)


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def write(name, value):
    (HERE / name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n', encoding='utf-8')


def sources():
    inventory = {Path(a['path']).name:a for a in CORPUS['sources']}
    expect(len(inventory)==13, 'inventory')
    if (ROOT/'.git').exists():
        rows = subprocess.check_output(['git','ls-tree','-l','HEAD:archive_20261121/03_sources'],
                                       cwd=ROOT,text=True).splitlines()
        actual = {r.split()[4]:(r.split()[2],int(r.split()[3])) for r in rows}
        expect(actual=={k:(v['git_blob'],v['bytes']) for k,v in inventory.items()}, 'Git source inventory')
    result={}
    for name in SOURCE_NAMES:
        path = SRC/name
        item=inventory[name]
        with fitz.open(path) as d:
            expect(len(d)==item['reader_pages'] and digest(path)==item['sha256'],name)
            result[name] = {'file':item['path'],'reader_pages':len(d),'sha256':digest(path)}
    return result


def tex():
    original = build.base()
    current = build.documents()
    for fname, data in current.items():
        expect((HERE/fname).read_text()==data,'regeneration '+fname)
    a,b=build.bounds(original)
    u=build.unit()
    book=current['single.tex']
    for before,after in reversed(build.EDITS):
        expect(book.count(after)==1,after)
        book=book.replace(after,before,1)
    expect(book==original[:a]+u+original[b:],'outside the reviewed material')
    for text in [u, original[a:b]]:
        expect(re.findall(r'\\egapar\{([\d.]+)\}',text)==list(ENTRIES), 'numbered paragraphs')
    expect(re.findall(r'\\tag\{([\d.]+)\}',u)==TAGS,'tag order')
    expect(re.findall(r'\\label\{eq:0:([\d.]+)\}',u)==TAGS,'equation labels')
    expect(u.count(r'\subsection{')==9, 'headings')
    expect(u.count(r'\section{')==2,'sections')
    for token,num in [(r'\origfootnote{',2),(r'\transnote{',18),('作者后出勘误。',11),
                      (r'\footnote{',10)]:
        expect(u.count(token)==num,token)
    diagrams=re.findall(r'\\begin\{tikzcd\}(.*?)\\end\{tikzcd\}',u,re.S)
    expect([re.findall(r'\\arrow\[([a-z]+)',d) for d in diagrams]==ARROWS,'diagram arrows')
    for item in [r'\theta\colon\BB\to\A',r"\theta''=\psi'_*(\theta)\circ\theta'",
                 r"\Psi''_*=\Psi'_*\circ\Psi_*",r'\A_{[\theta]}',
                 r'(u^\sharp_\theta)^\flat_\theta=u', r'(v^\flat_\theta)^\sharp_\theta=v',
                 r'\xrightarrow{v^\sharp}\F',r'\emph{有限直和}',r's(x)\neq0',
                 r's_\lambda=\varepsilon_{\lambda\mu}s_\mu',
                 r'\psi^*(\OO_X^*)',r'\E\xrightarrow{j}\G\xrightarrow{p}\F',
                 r'U\subseteq V',r'\OO_X^n|U']:
        expect(item in u,item)
    expect(r'$u^\sharp_\theta,u^\sharp,v^\flat_\theta' in current['single.tex'],'index subscript')
    return u

def pdf(name,unit):
    pdfpath=HERE/(name+'.pdf')
    local=build.standalone(unit) if name=='ringed' else unit
    with fitz.open(pdfpath) as doc:
        names=doc.resolve_names()
        loc={}
        for num in ENTRIES:
            t=names['para:0:'+num]
            expect(t['page']==names['entry:0:'+num]['page'], 'entry '+num)
            loc[num]=t['page']+1
        expect(list(loc.values())==sorted(loc.values()),'page sequence')
        start=names['heading:0:4']['page']+1
        end=loc['5.5.5']
        while end<=len(doc) and '这就完成了证明' not in ''.join(doc[end-1].get_text().split()):
            end+=1
        expect(end==len(doc) if name=='ringed' else end<len(doc),'ending')
        targets=[]
        text={}
        for n in range(start,end+1):
            p=doc[n-1]
            text[n]=''.join(p.get_text().split())
            for link in p.get_links():
                target=link.get('nameddest')
                # Marginal links for sections 3 and 6 may share the first or last sheet.
                if name=='main':
                    if n==start:
                        if link['from'].y1<p.rect.height-names['heading:0:4']['to'][1]-32:
                            continue
                        # The translator's note to 3.8.3 shares the footer with 4.1.1.
                        inherited=p.search_for('译注：原印此处的定义域')
                        if inherited and target=='para:0:3.8.1' and link['from'].y0>=inherited[0].y0-2:
                            continue
                    h=names['heading:0:6']
                    if n==end==h['page']+1 and link['from'].y0>=p.rect.height-h['to'][1]-22:
                        continue
                expect(target in names and link['page']==names[target]['page']>=0, str(link))
                targets.append(target)
        for num,p in loc.items():
            expect('（'+num+'）' in text[p],name+' '+num+' anchor')
        for s in [*PAGES,'4','5']:
            n=names['heading:0:'+s]['page']+1
            expect(start<=n<=end, s)
            if s in PAGES:
                expect(n==loc[s+'.1'],'heading left alone '+s)
        body=''.join(text.values())
        expect('拓扑赋环空间' in body and '有限直和' in body and '这就完成了证明' in body,'boundaries')
        expect(re.findall(r'\(([45]\.\d\.\d+\.\d)\)',body)==TAGS,'printed tags')
        expect(body.count('作者后出勘误。')==11,'author notes')
        if name=='ringed':
            expect(body.count('原注：')==2 and body.count('译注：')==18, 'classified notes')
        expected=Counter(re.findall(r'\\hyperlink\{([^}]+)\}',local))
        got=Counter(k for k in targets if k.startswith('para:'))
        expect(got==expected,'paragraph links '+str((expected-got,got-expected)))
        expect(sum(x.startswith('AMS.') for x in targets)==local.count(r'\hyperref[eq:'),'eq links')
        expect(sum(x.startswith('Hfootnote.') for x in targets)==30,'note links')
        expect(len(targets)==sum(expected.values())+30+local.count(r'\hyperref[eq:'),'link count')
        if name=='main':
            expect(names['para:0:6.0']['page']>=end-1,'boundary §6')
            for suffix,ids in INDEX.items():
                ipage=next(row[2] for row in doc.get_toc() if '第一卷原著'+suffix+'索引' in row[1])
                links=doc[ipage-1].get_links()
                for ident in ids:
                    key='para:0:'+ident
                    expect(any(l.get('nameddest')==key and l['page']==names[key]['page'] for l in links),key)
        return {'pages':len(doc),'section_reader_pages':[start,end],'pdf_sha256':digest(pdfpath),
                'tex_sha256':digest(HERE/FILES[name]), 'resolved_section_links':len(targets),
                'section_links_by_type':dict(Counter(re.split(r'[:.]',x)[0] for x in targets))},loc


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


def page_table(entries):
    lines=['# 第94版逐条页码','',
           '法文列记各条正文和证明的印页范围。文件页与两份中文读本都从1起计，旧序从0起计。中文列标明每条起页。原印跨页的内容详见[底本页表](SOURCE_MAP.md)。','',
           '| 条号 | 原印页 | 文件页 | 旧序 | 单行本 | 合订本 |',
           '|---|---:|---:|---:|---:|---:|']
    for x in entries:
        p,q,z=['–'.join(map(str,x[key])) for key in ('printed_pages','reader_pages','zero_based')]
        a,b=[x['start_in_chinese_pdf'][key] for key in ('ringed','main')]
        lines.append(f"| {x['number']} | {p} | {q} | {z} | [{a}](ringed.pdf#page={a}) | [{b}](main.pdf#page={b}) |")
    cross=[x['number'] for x in entries if len(x['printed_pages'])>1]
    lines+=['',f'共{len(entries)}条，其中{len(cross)}条跨页，分别是'+'、'.join(cross)+'。','',
            '## 图与公式','',
            '13个图式号依次为'+'、'.join(TAGS)+'。其中（4.2.2.2）为交换图，其余12个是公式。','',
            '| 条号 | 图形 | 图内箭头方向（依 TeX 出现次序） |',
            '|---|---|---|',
            '| 4.1.3 | 结合律 | 右、下、下、右 |',
            '| 4.1.3 | 交换律 | 右、右下、左下 |',
            '| 4.2.2 | 直像与三重张量积 | 右、下、下、右 |',
            '| 4.4.7 | 代数层同态 | 右、下、下、右 |',
            '| 5.4.7 | 覆盖的细化 | 下、右下、右上 |','',
            '[逐条页码数据](source-numbering.json) · [编译核验](CHECKS.json) · [校勘记录](COLLATION.md)','']
    return '\n'.join(lines)


def audit(record,with_logs):
    src=sources()
    unit=tex()
    outputs,locs={},{}
    for name in FILES:
        outputs[name],locs[name]=pdf(name,unit)
    entries=[dict(number=k,printed_pages=v,reader_pages=[i-1 for i in v],
                  zero_based=[i-2 for i in v],start_in_chinese_pdf={doc:l[k] for doc,l in locs.items()})
             for k,v in ENTRIES.items()]
    numbering={'source':src['EGAI.pdf']['file'],'entries':entries,'numbered_displays':TAGS}
    checks={'outputs':outputs,'source_files':src,'source_inventory_git_objects':13,
            'book_rebuilt_outside_declared_changes_unchanged':True,
            'numbered_paragraphs':len(entries),'numbered_displays':len(TAGS),'diagrams':len(ARROWS),'diagram_arrows':sum(map(len,ARROWS)),
            'new_index_links_to_body':7,'source_map':'source-numbering.json'}
    if record or with_logs:
        checks['xelatex']={n:logs(Path(t).stem) for n,t in FILES.items()}
        for n in outputs:
            expect(outputs[n]['pages']==checks['xelatex'][n]['pages_by_pass'][-1],n)
    if record:
        source=dict(file=src['EGAI.pdf']['file'],sha256=src['EGAI.pdf']['sha256'],
                    pdf_reader_pages=[34,53],physical_pages_zero_based=[33,52],printed_pages=[35,54],
                    end='（5.5.5）证明末，第一卷第54页下部第6节标题前。')
        nxt=dict(source=source['file'],sha256=source['sha256'],pdf_reader_page=53,
                 physical_page_zero_based=52,printed_page=54,
                 description='同页下部第0章第6节“平坦性”节题、（6.0）及原注（1）。原印第55页首接张量积映射之像的记号，随后是6.1和（6.1.1）。')
        complete=dict(description='第一卷第0章第4节“赋环空间”、第5节“拟凝聚层与凝聚层”全节回校。',
                      subsections=9,existing_paragraphs_collated=len(entries),
                      cross_page_paragraphs=sum(len(v)>1 for v in ENTRIES.values()),diagrams=5,diagram_arrows=18,
                      numbered_displays=13,author_footnotes=2,author_errata_entries=11,translator_notes=18,
                      notation_index=17,terminology_index=46,contents_entries=11)
        edition=dict(edition=94,formal_predecessor=93,source=source,next=nxt,outputs=outputs,
                     full_translation_complete=False,all_corpus_verified_complete=False)
        write('source-numbering.json',numbering)
        (HERE/'NUMBERING.md').write_text(page_table(entries),encoding='utf-8')
        write('edition.json',dict(**edition,parent_head=PRIOR['parent_remote_main'],previous_tex_sha256=build.OLD_SHA,
                                  completed=complete['description'],errata='COLLATION.md'))
        write('HANDOVER_STATE.json',dict(**edition,parent_remote_main=PRIOR['parent_remote_main'],completed=complete,
                                        unpublished_later_draft=None,corpus='../EGA_v90/CORPUS.json',
                                        pending_issues='PENDING_ISSUES.md',verification='CHECKS.json',
                                        source_numbering='source-numbering.json'))
        write('CHECKS.json',checks)
    else:
        expect(numbering==json.loads((HERE/'source-numbering.json').read_text()),'numbering or pagination changed')
        expect(page_table(entries)==(HERE/'NUMBERING.md').read_text(encoding='utf-8'),'printed page table')
        meta=json.loads((HERE/'HANDOVER_STATE.json').read_text())
        for n,out in outputs.items():
            for key,val in out.items():
                if key!='pdf_sha256':
                    expect(meta['outputs'][n][key]==val,n+' '+key)
    print(json.dumps(checks,ensure_ascii=False,indent=2))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--logs',action='store_true',help='check the three build passes')
    ap.add_argument('--record',action='store_true',help='write edition records after a full build')
    opt=ap.parse_args()
    audit(opt.record,opt.logs)
