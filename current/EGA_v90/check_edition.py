"""Offline tests of the distributed files. Use --logs after a local rebuild."""
from pathlib import Path
from hashlib import sha256
import re, sys, json
import fitz
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = {'main':'single', 'section21':'section21','errata':'errata'}
TAGS = ['3.1.10.3','3.1.10.4','4.2.1.5','6.2.4.1','10.4.12.1']
SOURCES = {'EGAIV.4.pdf':'f79e211fcf94d19e200e3dbc96faeeb5a423342137a9ad0bbe4626c555c3f84f',
           'EGAI.pdf':'78d209f1d58e53f679944f336eaca5ac73f68bd811b1fbe6e655e1d4270bbb2d',
           'EGAIII.1.pdf':'50aa0f675c08217fe7c97b00f0610fea719acff4c828a25401e5c72d9ce793d4'}

def require(ok,msg):
    if not ok: raise ValueError(msg)

def sha(f):
    return sha256(f.read_bytes()).hexdigest()

def log_info(doc):
    logs = [(HERE/'build'/f'{doc}.pass{i}.txt').read_text(errors='replace') for i in range(1,4)]
    pages=[]
    for i,log in enumerate(logs):
        m = re.search(r'Output written on .*?\((\d+) pages?',log)
        require(m and 'Fatal error' not in log and 'Undefined control sequence' not in log, f'{doc} pass {i+1}')
        pages.append(int(m[1]))
    bad = ['Overfull','Missing character','undefined references','undefined on input',
           'multiply defined','Label(s) may have changed','LaTeX Error','Emergency stop']
    for term in bad:
        require(term not in logs[-1],doc+' '+term)
    require(pages[-1]==pages[-2],doc+' unstable pagination')
    t=logs[-1]
    return {'engine':t.splitlines()[0], 'passes':3, 'pages_by_pass':pages,
            'overfull':t.count('Overfull'), 'missing_glyph':t.count('Missing character'),
            'underfull_hbox':t.count('Underfull \\hbox'), 'underfull_vbox':t.count('Underfull \\vbox'),
            'font_warnings':t.count('LaTeX Font Warning:'),
            'largest_size_substitution_pt':re.findall(r'up to ([0-9.]+)pt have occurred',t),
            'undefined_reference_or_fatal_errors':0}

def audit(logs=False):
    for file,h in SOURCES.items():
        require(sha(ROOT/'archive_20261121'/'03_sources'/file)==h, 'source '+file)
    md=build.documents()
    for name,body in md.items():
        require(body.encode()==(HERE/name).read_bytes(),name+' regeneration')
        require(body.count(build.errata())==1,name+' complete errata')
    for key in ('section21.tex','single.tex'):
        part=md[key].split(r'\egap{21.4.3}')[1].split(r'\egap{21.4.4}')[0]
        require(part.count(r'\mathscr M_f^{**}')==4,key+' 21.4.3')
        require(r'f_1=f_{(Y_1)}' in md[key] and r"\operatorname{div}((t'_x)^n)" in md[key],key+' B53')
    book=md['single.tex']
    require(book.count('我们仍将在该章的提要中列出它')==1,'I Sommaire')
    for item in [r'PMIHES_1960__4__5_0',r'X_n=\widehat X\times_{\widehat Y}Y_n',
                 r'\mathscr H=\Ker(u)',r'n>0$、$k>0$',r'\mathscr F=\Coker(v)']:
        require(item in book,'I/III '+item)
    for _,note in build.B01notes.NOTES: require(book.count(note)==1,'B1-4 notes')
    s=build.errata()
    sections=re.split(r'\\OrigPage\{(\d+)\}',s)
    require(list(map(int,sections[1::2]))==list(range(345,362)),'source page sequence')
    groups=[r.count(r'\Typo{') for r in sections[2::2]]
    require(groups==[26,33,6]+[0]*14,'A groups')
    starts=[len(re.findall(r'\\Corr\{\d+\}',r)) for r in sections[2::2]]
    require(starts==[0,0,12,5,2,3,4,4,1,0,1,2,10,9,0,0,0],'B page distribution '+str(starts))
    require(list(map(int,re.findall(r'\\Corr\{(\d+)\}',s)))==list(range(1,54)),'B sequence')
    require(re.findall(r'\\tag\{([^}]+)\}',s)==TAGS, 'equations')
    diagrams=re.findall(r'\\begin\{tikzcd\}(.*?)\\end\{tikzcd\}',s,re.S)
    require(len(diagrams)==2 and all(t.count(r'\arrow[r')==2 and t.count(r'\arrow[d')==2 for t in diagrams),'squares')
    require(s.count(r'\textbf{原注（1）。}')==1,'B30 original note')
    outputs={}; txt=None
    for stem,tex in DATA.items():
        f=HERE/(stem+'.pdf')
        with fitz.open(f) as pdf:
            heads=[p for l,h,p in pdf.get_toc() if h=='勘误与增补（清单三）']
            require(len(heads)==1,stem+' bookmark')
            start=heads[0]
            texts=[''.join(pdf[j].get_text(clip=fitz.Rect(0,115,596,842)).split()) for j in range(start-1,start+20)]
            t=''.join(texts)
            if txt is None: txt=texts
            require(txt==texts,stem+' PDF text differs (page headers, whitespace excluded)')
            require(list(map(int,re.findall(r'〔原印(\d+)〕',t)))==list(range(345,362)),stem+' PDF original pages')
            expected=list(range(1,27))+[25]+list(range(27,54)) # B26 quotes B25
            require(list(map(int,re.findall(r'（ErrIV，(\d+)）',t)))==expected,stem+' B numbers')
            for x in TAGS+['译者补证（21.4.13）','出版编号29470','印刷编号20298']:
                require(x in t,stem+' missing '+x)
            out={'pages':len(pdf),'errata_reader_pages':[start,start+20],
                 'tex_sha256':sha(HERE/(tex+'.tex')),'pdf_sha256':sha(f)}
            if logs:
                out['build']=log_info(tex)
                require(out['build']['pages_by_pass'][-1]==len(pdf),stem+' page count')
            outputs[stem]=out
    return dict(outputs=outputs, printed_pages=list(range(345,362)),A_groups=groups[:3],B_starts=starts,
                diagrams=2, numbered_equations_and_diagrams=TAGS,original_footnotes=1,
                identical_errata_pages_excluding_headers_and_whitespace=len(txt),
                normalized_errata_text_by_page_sha256=[sha256(x.encode()).hexdigest() for x in txt])

if __name__=='__main__':
    result=audit('--logs' in sys.argv)
    if '--report' in sys.argv:
        print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        saved=json.loads((HERE/'CHECKS.json').read_text())
        for k,v in result['outputs'].items():
            ref=saved['outputs'][k]
            for key in ('pages','tex_sha256','errata_reader_pages'):
                require(v[key]==ref[key],k+' '+key)
            if '--logs' not in sys.argv: require(v['pdf_sha256']==ref['pdf_sha256'],k+' released pdf')
        print('OK: 65 groups, Err IV 1-53, 17 source pages, 21 matching PDF pages, validated sources and outputs.')
