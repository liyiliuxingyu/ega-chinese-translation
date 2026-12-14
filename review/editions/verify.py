"""Read-only checks of PDF links, the index destinations and the build inventory."""
import argparse
import csv
from pathlib import Path
from hashlib import sha256
import json
import pypdf

HERE=Path(__file__).resolve().parent
def ordered_index(doc, dest, named_at, rows, kind):
    """Match the original page spans only, without counting editorial cross-links."""
    def pos(key):
        target=dest[key]
        return doc.get_destination_page_number(target),-float(target.top)

    pages=sorted({int(row['index_printed_page']) for row in rows})
    bounds=[pos('orig:IV4:'+str(page)) for page in pages]+[pos('iv4:end:'+kind)]
    counts={}
    for page,lo,hi in zip(pages,bounds,bounds[1:]):
        expected=[k for row in rows if int(row['index_printed_page'])==page
                  for k in row['original_ref_anchor'].split(' / ')]
        actual=[key for location,key in named_at if lo<location<hi and key.startswith('new:IV-')]
        if actual!=expected:
            raise ValueError((kind,page,'original reference order',actual,expected))
        counts[page]=len(actual)
    return counts


def inspect(path):
    doc=pypdf.PdfReader(path)
    dest=doc.named_destinations
    links=0
    direct=0
    named=[]
    named_at=[]
    errors=[]
    for i,page in enumerate(doc.pages,1):
        for entry in page.get('/Annots',[]):
            obj=entry.get_object()
            if obj.get('/Subtype')!='/Link':
                continue
            action=obj.get('/A',{})
            if action.get('/S')=='/URI': continue
            goal=action.get('/D',obj.get('/Dest'))
            if isinstance(goal,str):
                named.append(goal)
                if goal.startswith('new:IV-'):
                    # TeX destinations lie on the baseline. Use the lower edge
                    # to exclude links on the same line as the notes heading.
                    rect=obj['/Rect']
                    named_at.append(((i-1,-float(rect[1])),goal))
                if goal not in dest or not 0<=doc.get_destination_page_number(dest[goal])<len(doc.pages):
                    errors.append((i,goal))
            elif isinstance(goal,list):
                direct+=1
                if doc.get_page_number(goal[0].get_object()) is None:errors.append((i,'page'))
            else:errors.append((i,str(goal)))
            links+=1
    if errors:raise ValueError((path,errors[:10]))
    result={'pages':len(doc.pages),'links':links,'direct':direct,'invalid':len(errors)}
    for filename,marker in [('iv4-references.csv','IVIndexStandalone'),('iv4-terms.csv','IVTermsStandalone')]:
        if path.stem not in ('single','EGA-IV'):continue
        source=path.with_suffix('.tex').read_text('utf8')
        if marker not in source:continue
        with (HERE/filename).open(encoding='utf8') as f:
            rows=list(csv.DictReader(f))
            keys=[key for r in rows for key in r['original_ref_anchor'].split(' / ')]
        for key in set(keys):
            if key not in dest or named.count(key)<keys.count(key):
                raise ValueError((path,key,named.count(key),keys.count(key)))
        result[filename]=dict(occurrences=len(keys),distinct=len(set(keys)))
        kind='index' if marker=='IVIndexStandalone' else 'terminology'
        if r'\hypertarget{iv4:end:'+kind+'}' in source:
            result[filename]['ordered_by_print_page']=ordered_index(doc,dest,named_at,rows,kind)
    return result

def check(folder):
    for line in (folder/'SHA256SUMS').read_text('utf8').splitlines():
        key,file=line.split('  ',1)
        if Path(file).name!=file or sha256((folder/file).read_bytes()).hexdigest()!=key:
            raise ValueError(file)
    audit=json.loads((folder/'audit.json').read_text('utf8'))
    findings={}
    for name,report in audit.items():
        for ext in ('tex','pdf'):
            if sha256((folder/(name+'.'+ext)).read_bytes()).hexdigest()!=report[ext+'_sha256']:
                raise ValueError((name,ext))
        result=inspect(folder/(name+'.pdf'))
        if report['passes'][-2:]!=[result['pages']]*2:raise ValueError(name)
        findings[name]=result
    return findings

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('folder',type=Path)
    opts=cli.parse_args()
    print(json.dumps(check(opts.folder),indent=2,ensure_ascii=False))
