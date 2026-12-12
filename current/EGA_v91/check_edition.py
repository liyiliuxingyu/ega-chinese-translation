"""Audit released files, or a fresh 3-pass build with --logs. Requires PyMuPDF."""
from pathlib import Path
from hashlib import sha256
import re,sys,json,collections,fitz
import build
from build import HERE, check

ROOT=HERE.parents[1]
BASE=ROOT/'archive_20261121'/'03_sources'
SRC='78d209f1d58e53f679944f336eaca5ac73f68bd811b1fbe6e655e1d4270bbb2d'
IDS=[f'1.{i}.{j}' for i,count in enumerate((7,2,8,5,6,8,2,5)) for j in range(1,count+1)]
PAGES=[n for n,k in enumerate([5,4,4,6,4,4,5,2,4,5],11) for _ in range(k)]
CROSS={'1.0.5','1.2.4','1.3.2','1.4.1','1.5.4','1.6.2'}
FIG={'1.4.1':1,'1.4.2':2,'1.4.5':1,'1.5.6':3,'1.6.2':1}

def digest(b):
    return sha256(b).hexdigest()

def sha(p):
    return digest(p.read_bytes())

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf8'))

def logs(name):
    pages=[]
    for i in range(1,4):
        s=(HERE/'build'/f'{name}.pass{i}.txt').read_text(errors='replace')
        m=re.search(r'Output written on .*?\((\d+) pages?',s)
        check(m and not any(x in s for x in ['Fatal error','Undefined control sequence','Emergency stop','LaTeX Error']), name+' pass '+str(i))
        pages.append(int(m[1]))
    check(pages[1]==pages[2],name+' pagination')
    for term in ['Overfull','Missing character','undefined references','undefined on input',
                 'multiply defined','Label(s) may have changed','Unresolved','not been referenced']:
        check(term not in s,name+' '+term)
    return dict(engine=s.splitlines()[0],pages_by_pass=pages,overfull=0,missing_glyph=0,
            undefined_reference_or_fatal_errors=0,underfull_hbox=s.count(r'Underfull \hbox'),
            underfull_vbox=s.count(r'Underfull \vbox'),font_warnings=s.count('LaTeX Font Warning:'),
            largest_size_substitution_pt=re.findall(r'up to ([0-9.]+)pt have occurred',s))

def audit(with_logs):
    check(sha(BASE/'EGAI.pdf')==SRC,'I source hash')
    with fitz.open(BASE/'EGAI.pdf') as src: check(len(src)==227,'I pages')
    docs=build.documents()
    for name,doc in docs.items():
        check((HERE/name).read_bytes()==doc.encode(),name+' regeneration')
    sec=build.unit()
    numbering=re.split(r'\\egapar\{([\d.]+)\}',sec)
    check(numbering[1::2]==IDS,'numbers')
    sub=re.findall(r'\\hypertarget\{heading:0:(1\.\d)\}',sec)
    check(sub==[f'1.{n}' for n in range(8)],'subsection anchors')
    links=re.findall(r'\\hyperlink\{para:0:([\d.]+)\}\{([\d.]+)\}',sec)
    check(len(links)==39 and all(a==b and a in IDS for a,b in links),'cross references')
    check(sec.count(r'\transnote{')==2 and sec.count(r'\origfootnote{')==0,'notes')
    for token in [r's(s_1m_2-s_2m_1)=0',r'S_f^{-1}A,S_f^{-1}M',r'\xrightarrow[i_M^S]{}',
                 r'\rho_A^{S_\beta,S_\alpha}',r'\frac{sa}{ss_\alpha}',r'\longleftarrow',
                 r"\rho_M^{S,S'}",r'\overset{\tau}{\sim}',r'\varphi_{n+k,n}(z)=0',
                 r'\rho^n_{fg,f}(z)=g^nz',r'\mathfrak a+\mathfrak n']:
        check(token in sec,token)
    for token in [r'$B\mathfrak I,\mathfrak I B$',r'$\mathfrak r(\mathfrak a)$（$\mathfrak a$ 为理想）&0，1.1.1',
                  r'双同态&0，1.0.2']:
        check(token in docs['single.tex'],token)
    rows=[]
    for num,p,fragment in zip(IDS,PAGES,numbering[2::2]):
        diagrams=re.findall(r'\\begin\{tikzcd\}(.*?)\\end\{tikzcd\}',fragment,flags=re.S)
        check(len(diagrams)==FIG.get(num,0),'figure count '+num)
        dirs=[re.findall(r'\\arrow\[([lrd]+)',a) for a in diagrams]
        expected=(['d','ddl','ddr','dl','dr','rr'] if num=='1.4.5' else ['r','d','d','r'])
        check(all(x==expected for x in dirs),'directions '+num)
        rows.append(dict(number=num,printed_pages=[p,p+1] if num in CROSS else [p],
            reader_pages=[p-1,p] if num in CROSS else [p-1],physical_zero_based_start=p-2,
            diagram_directions=dirs,translator_notes=fragment.count(r'\transnote{'),
            translation_reader_start={}))
    check(len(rows)==43,'coverage')
    outputs={}
    excerpts={}
    rendered={}
    for name,tex in [('fractions','fractions'),('main','single')]:
        pdf=HERE/(name+'.pdf')
        with fitz.open(pdf) as d:
            dest=d.resolve_names()
            first=dest['heading:0:1']['page']
            end=dest['para:0:1.7.5']['page']
            for row in rows:
                n=row['number']
                pos=dest['para:0:'+n]['page']
                check(pos==dest['entry:0:'+n]['page'] and first<=pos<=end,n+' target')
                row['translation_reader_start'][name]=pos+1
            targets=[]
            texts=[]
            for j in range(first,end+1):
                page=d[j]
                for link in page.get_links():
                    target=link.get('nameddest','')
                    if target.startswith('para:0:1.'):
                        check(link.get('page')==dest[target]['page'],target)
                        targets.append(target[7:])
                text=''.join(page.get_text(clip=fitz.Rect(0,115,596,733)).split())
                if j==end: text=text.split('§2不可约空间')[0]
                texts.append(text)
            check(collections.Counter(targets)==collections.Counter(a for a,b in links),name+' PDF links')
            excerpts[name]=texts
            rendered[name]=[digest(d[j].get_pixmap(clip=fitz.Rect(0,115,596,733),
                              matrix=fitz.Matrix(2,2),colorspace=fitz.csGRAY).samples) for j in range(first,end)]
            check('Nakayama' in texts[-1] and '的素理想的集合。' in texts[-1],name+' end')
            out=dict(pages=len(d),section_reader_pages=[first+1,end+1],
                     pdf_sha256=sha(pdf),tex_sha256=sha(HERE/(tex+'.tex')),resolved_section_links=len(targets))
            if with_logs:
                out['build']=logs(tex)
                check(out['build']['pages_by_pass'][-1]==len(d),'log pages')
            if name=='main':
                out['I_notation_index_start']=next(p for level,t,p in d.get_toc() if t=='第一卷原著记号索引')
                first_err=next(p for level,t,p in d.get_toc() if t=='勘误与增补（清单三）')
                kept=[digest(''.join(d[j].get_text(clip=fitz.Rect(0,115,596,842)).split()).encode()) for j in range(first_err-1,first_err+20)]
                check(kept==read('../EGA_v90/CHECKS.json')['normalized_errata_text_by_page_sha256'],'previous errata')
                out['v90_errata_reader_pages']=[first_err,first_err+20]
            outputs[name]=out
    # The two font subsets encode several mathematical symbols differently.
    # Compare rendered glyphs through page 12. The last page has a different
    # interline stretch in the book, where section 2 starts below this paragraph.
    check(rendered['fractions']==rendered['main'] and len(rendered['main'])==12,'rendered body')
    check(excerpts['fractions'][-1]==excerpts['main'][-1],'last paragraph text')
    return dict(outputs=outputs,source_sha256=SRC,sections=8,paragraphs=43,diagrams=sum(FIG.values()),
                diagram_arrows=34,author_footnotes=0,translator_notes=2,
                identical_body_rasters_at_144dpi=12,identical_last_paragraph_text=True,preserved_errata_pages=21,
                renderer_version=list(fitz.version),body_raster_sha256=rendered['main'],
                raw_text_extraction_identical=[a==b for a,b in zip(excerpts['main'],excerpts['fractions'])],
                standalone_text_by_page_sha256=[digest(t.encode()) for t in excerpts['main']]),rows

if __name__=='__main__':
    local='--logs' in sys.argv
    result,rows=audit(local)
    if '--report' in sys.argv:
        print(json.dumps(dict(checks=result,rows=rows),ensure_ascii=False,indent=2))
    else:
        check(rows==read('source-numbering.json')['entries'],'saved numbering')
        ref=read('CHECKS.json')
        for key,val in result['outputs'].items():
            for field,x in val.items():
                if field=='build' or (field=='pdf_sha256' and local): continue
                check(x==ref['outputs'][key][field],key+' '+field)
        print('OK: 43 paragraphs, 8 diagrams, 34 arrows, 39 links, 2 notes, both TeX sources, both PDFs, 21 retained errata pages.')
