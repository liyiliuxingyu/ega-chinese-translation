"""Read-only checks of PDF links, the index destinations and the build inventory."""
import argparse
import csv
from pathlib import Path
from hashlib import sha256
import json
import pypdf

HERE=Path(__file__).resolve().parent
def inspect(path):
    doc=pypdf.PdfReader(path)
    dest=doc.named_destinations
    links=0
    direct=0
    named=[]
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
        if marker not in path.with_suffix('.tex').read_text('utf8'):continue
        with (HERE/filename).open(encoding='utf8') as f:
            keys=[key for r in csv.DictReader(f) for key in r['original_ref_anchor'].split(' / ')]
        for key in set(keys):
            if key not in dest or named.count(key)<keys.count(key):
                raise ValueError((path,key,named.count(key),keys.count(key)))
        result[filename]=dict(occurrences=len(keys),distinct=len(set(keys)))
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
