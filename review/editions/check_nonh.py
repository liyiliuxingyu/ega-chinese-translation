"""Check R822 page concordance without scanning the originals.
python check_nonh.py [folder] [proof.pdf]
Needs pypdfium2. The table contains no scan or correspondence.
"""
import csv,json,sys,re,hashlib
from pathlib import Path
from pypdfium2 import PdfDocument,raw
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
meta=json.loads((base/'nonh-coverage-822.json').read_text('utf-8-sig'))
def check(f,key):
 digest=hashlib.sha256(f.read_bytes()).hexdigest()
 assert digest==meta[key],(f.name,key,digest)
 return f
table=check(base/'nonh-coverage-822.csv','table_sha256')
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build,r822
src=r822.part(build.assemble('r822')[0])
assert hashlib.sha256(src.encode()).hexdigest()==meta['text_sha256']
file=Path(sys.argv[2]) if len(sys.argv)>2 else base.parent/'pdf'/'r822.pdf'
pdf=PdfDocument(check(file,'proof_sha256'))
assert meta['proof_pages'][-2:]==[len(pdf)]*2
names={'F':'EGA5_francais.pdf','M':'25.pdf','E':'EGAVaiello.pdf','S':'EGAV1-2.ps','L':'EGAV6.ps'}
byname={v:k for k,v in names.items()}
expected={(k,j)for k,a,b in [('F',95,171),('M',97,185),('E',62,112),('S',1,6),('L',1,24)] for j in range(a,b+1)}
letters={('E',112),('F',148),('F',149),('M',135),('M',136)}
blank={('M',n) for n in (97,98,140,158,166,174)}
with table.open(encoding='utf-8-sig',newline='') as fp:rows=list(csv.DictReader(fp))
match={(byname[r['source']],int(r['reader_page'])):r for r in rows}
assert expected==set(match) and len(rows)==len(match)==meta['records']==247
assert set(map(tuple,meta['excluded']))==letters and {('M',n) for n in meta['blank_m']}==blank
targets=set();pairs=set();ink=0
for (k,j),r in match.items():
 dest=r['target']
 if (k,j) in letters:
  assert not dest and not r['page_raster_gray_144dpi_sha256'] and r['scope']=='仅登记'
  continue
 assert re.fullmatch('[0-9a-f]{64}',r['page_raster_gray_144dpi_sha256'])
 assert re.fullmatch('[0-9a-f]{64}',r['source_sha256'])
 ink+=1
 if k=='M':
  assert int(r['printed_page'])==int(r['handwritten_foot'])==j-1
  assert (int(r['body_ink_LT100'])==0)==((k,j) in blank)
 if (k,j) in blank:
  assert not dest and r['scope']=='空白面'
  continue
 assert dest and dest not in targets
 targets.add(dest)
 cmd=r'\hypertarget{'+dest+'}{}'
 assert src.count(cmd)==1 and 1+src.count('\n',0,src.index(cmd))==int(r['chapter_tex_line'])
 ref=raw.FPDF_GetNamedDestByName(pdf.raw,dest.encode())
 assert ref,dest
 assert raw.FPDFDest_GetDestPageIndex(pdf.raw,ref)+1==int(r['proof_822_page'])
 if r['parallel_source']:
  k2,j2=byname[r['parallel_source']],int(r['parallel_file_page'])
  other=match[k2,j2]
  assert {k,k2}=={'F','M'} and byname[other['parallel_source']]==k and int(other['parallel_file_page'])==j
  assert other['proof_822_page']==r['proof_822_page']
  pairs.add((j,j2) if k=='F' else (j2,j))
assert len(targets)==meta['positions']==236 and len(pairs)==meta['same_leaf_pairs']==74 and ink==meta['raster_count']==242
assert src.count(r'\begin{tikzcd}')==5 and src.count(r'\begin{tikzpicture}')==1
assert 'V-L-letter' not in src
print('R822',len(rows),'rows,',len(targets),'destinations,',len(pairs),'paired leaves,',len(blank),'blank,',len(letters),'metadata only,',len(pdf),'proof pages')
