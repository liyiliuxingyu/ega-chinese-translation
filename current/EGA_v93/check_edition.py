"""Audit v93. Rebuild metadata only with --record. Run on a clean checkout without --logs."""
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
    '2.2': [23]*5, '3.1':[23,(23,24),24,24,25,25],
    '3.2':[(25,26),(26,27),27,27,27,(27,28)], '3.3':[28,(28,29),29],
    '3.4':[29,29,29,(29,30),30,30], '3.5':[(30,31),31,31,32,(32,33),33],
    '3.6':[33,33], '3.7':[34,34], '3.8':[35,35,35],
}
ENTRIES = {f'{s}.{i}':list(p) if isinstance(p,tuple) else [p]
           for s,seq in PAGES.items() for i,p in enumerate(seq,1)}
TAGS = ['3.3.2.1','3.5.1.1',*[f'3.5.3.{n}' for n in range(1,4)],
        *[f'3.5.4.{n}' for n in range(1,5)],'3.5.5.1']
SOURCE_NAMES = ['EGAI.pdf','EGAII.pdf','EGAIII.2.pdf','EGAIV.4.pdf']
FILES = {'sheaves':'sheaves.tex', 'main':'single.tex'}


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
    for token,num in [(r'\origfootnote{',6),(r'\transnote{',6),('作者后出勘误。',4),
                      (r'\footnote{',4),(r'\cH_\lambda',4)]:
        expect(u.count(token)==num,token)
    diagrams=re.findall(r'\\begin\{tikzcd\}(.*?)\\end\{tikzcd\}',u,re.S)
    expect(len(diagrams)==4,'diagrams')
    for d in diagrams:
        expect(re.findall(r'\\arrow\[([a-z]+)',d)==['r','d','d','r'],d)
    for item in [r's\in\Gamma(V,\F)', r'u_V(s)',r'\F_1',r"\F'_1",r'\overline{\psi(S)}',
                 r'\F\xrightarrow{\rho_\F}1_X^*(\F)\xrightarrow{u^\sharp}\F',
                 r"\psi''_x=\psi_x\circ\psi'_{\psi(x)}",r'\psi_x\circ\rho_{\psi(x)}',
                 r'\theta_{\alpha\beta}\colon\F(U_\alpha)\to\F(U_\beta)',
                 r"\psi_x\bigl(u_{\psi(x)}(s_{\psi(x)})\bigr)",
                 r'\Gamma(U,\F)\longrightarrow\Gamma(V,\F)']:
        expect(item in u,item)
    return u


def pdf(name,unit):
    pdfpath=HERE/(name+'.pdf')
    with fitz.open(pdfpath) as doc:
        names=doc.resolve_names()
        loc={}
        for num in ENTRIES:
            t=names['para:0:'+num]
            expect(t['page']==names['entry:0:'+num]['page'], 'entry '+num)
            loc[num]=t['page']+1
        expect(list(loc.values())==sorted(loc.values()),'page sequence')
        start,end=min(loc.values()),max(loc.values())
        expect(len(doc)==end if name=='sheaves' else len(doc)>end, 'ending')
        text={}
        targets=[]
        for n in range(start,end+1):
            p=doc[n-1]
            text[n]=''.join(p.get_text().split())
            for link in p.get_links():
                if name=='main' and n==end:
                    # Section 4 starts above the footnote to 3.8.3 on this page.
                    note = p.search_for('译注：原印此处的定义域')
                    expect(len(note)==1, 'final translator note')
                    if p.rect.height-names['heading:0:4']['to'][1] <= link['from'].y0 < note[0].y0-2:
                        continue
                target=link.get('nameddest')
                expect(target in names and link['page']==names[target]['page']>=0, str(link))
                targets.append(target)
        for num,p in loc.items():
            expect('（'+num+'）' in text[p],name+' '+num+' anchor')
        for s in [*PAGES,'3']:
            n=names['heading:0:'+s]['page']+1
            expect(start<=n<=end, s)
        body=''.join(text.values())
        expect('诺特归纳原理' in body and '下的逆像之交' in body, 'boundaries')
        expect(re.findall(r'\((3\.\d\.\d\.\d)\)', body)==TAGS, 'printed tags')
        expect(body.count('原注：')==6 and body.count('作者后出勘误。')==4, 'classified notes')
        expected=Counter(re.findall(r'\\hyperlink\{([^}]+)\}',unit))
        if name=='sheaves':
            del expected['para:0:2.1.1'],expected['para:0:5.5.1']
        expect(Counter(k for k in targets if k.startswith('para:'))==expected,'paragraph links '+str(targets))
        expect(sum(x.startswith('AMS.') for x in targets)==unit.count(r'\hyperref[eq:'), 'equation links')
        expect(sum(x.startswith('Hfootnote.') for x in targets)==16,'note links')
        expect(len(targets)==sum(expected.values())+16+unit.count(r'\hyperref[eq:'),'link count')
        if name=='main':
            expect(names['para:0:4.1.1']['page']>=end-1,'boundary §4')
            for suffix,ids in [('记号',['3.5.3','3.5.4']), ('术语',['3.5.6','3.1.2'])]:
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
            'numbered_paragraphs':len(entries),'numbered_displays':len(TAGS),'diagrams':4,'diagram_arrows':16,
            'index_links_to_body':4,'source_map':'source-numbering.json'}
    if record or with_logs:
        checks['xelatex']={n:logs(Path(t).stem) for n,t in FILES.items()}
        for n in outputs:
            expect(outputs[n]['pages']==checks['xelatex'][n]['pages_by_pass'][-1],n)
    if record:
        source=dict(file=src['EGAI.pdf']['file'],sha256=src['EGAI.pdf']['sha256'],
                    pdf_reader_pages=[22,34],physical_pages_zero_based=[21,33],printed_pages=[23,35],
                    end='（3.8.3）证明末，原印第35页第4节标题前。')
        nxt=dict(source=source['file'],sha256=source['sha256'],pdf_reader_page=34,
                 physical_page_zero_based=33,printed_page=35,
                 description='同页下部第0章第4节“赋环空间”节题及4.1小节题，从（4.1.1）起。首段跨至原印第36页，核清单一（0，4.1.1）。')
        complete=dict(description='第一卷第0章2.2“诺特空间”和第3节“层的补充知识”全节回校。',
                      subsections=9,existing_paragraphs_collated=len(entries),
                      cross_page_paragraphs=sum(len(v)>1 for v in ENTRIES.values()),diagrams=4,diagram_arrows=16,
                      numbered_displays=10,author_footnotes=6,author_errata_notes=4,translator_notes=6,
                      notation_index=8,terminology_index=24)
        edition=dict(edition=93,formal_predecessor=92,source=source,next=nxt,outputs=outputs,
                     full_translation_complete=False,all_corpus_verified_complete=False)
        write('source-numbering.json',numbering)
        write('edition.json',dict(**edition,parent_head=PRIOR['parent_remote_main'],previous_tex_sha256=build.OLD_SHA,
                                  completed=complete['description'],errata='errata93.md'))
        write('HANDOVER_STATE.json',dict(**edition,parent_remote_main=PRIOR['parent_remote_main'],completed=complete,
                                        unpublished_later_draft=None,corpus='../EGA_v90/CORPUS.json',
                                        pending_issues='PENDING_ISSUES.md',verification='CHECKS.json',
                                        source_numbering='source-numbering.json'))
        write('CHECKS.json',checks)
    else:
        expect(numbering==json.loads((HERE/'source-numbering.json').read_text()),'numbering or pagination changed')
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
