"""Compare printed marks on the separately titled English EGA V witness and the merged edition."""
import argparse
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

import fitz
import numpy as np
from scipy.ndimage import maximum_filter, label, find_objects


def raster(page):
    pix = page.get_pixmap(matrix=fitz.Matrix(3,3),colorspace=fitz.csGRAY,alpha=False)
    a = np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
    mask = np.zeros((2526,1836),dtype=bool)
    mask[:a.shape[0],:a.shape[1]] = a<128
    return mask


def outliers(a,b):
    missing=a & ~maximum_filter(b,size=5)
    labs,n = label(missing,structure=np.ones((3,3)))
    objects=find_objects(labs)
    return int(missing.sum()), [ [int(xs.start),int(ys.start),int(xs.stop),int(ys.stop)] for i,(ys,xs) in enumerate(objects,1)
                                if np.count_nonzero(labs[ys,xs]==i)>=9 ]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('archive_sources',type=Path)
    ap.add_argument('result',type=Path)
    args=ap.parse_args()
    ps=args.archive_sources/'EGAV5.ps'
    merged=args.archive_sources/'EGAVaiello.pdf'
    digests={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ps,merged)}
    assert digests=={'EGAV5.ps':'e2578e9ef0d2a55541f2162d0e56f7ddf687d4002f4f166892128bb8dc20224c',
                     'EGAVaiello.pdf':'23a20ef32fd16a1bd623c0c08ac080d04fc94f248de12133b713a19d6b0330d9'}
    with tempfile.TemporaryDirectory() as tmp:
        pdf=Path(tmp)/'independent.pdf'
        subprocess.run(['gs','-q','-dSAFER','-dNOPAUSE','-dBATCH','-sDEVICE=pdfwrite','-sPAPERSIZE=a4','-sOutputFile='+str(pdf),str(ps)],check=True)
        results=[]
        with fitz.open(pdf) as left,fitz.open(merged) as right:
            assert len(left)==61 and len(right)==112
            for n in range(2,62):
                a,b=raster(left[n-1]),raster(right[n-1])
                x,rects=outliers(a,b)
                y,rects2=outliers(b,a)
                results.append({'physical_page':n,'independent_ink':int(a.sum()),'merged_ink':int(b.sum()),
                    'unmatched_ink_independent':x,'unmatched_ink_merged':y,'clusters_at_least_9_pixels':[rects,rects2]})
        args.result.write_text(json.dumps({'source_sha256':digests,'pixels_per_pt':3,'ink_threshold':128,'pixel_tolerance':2,
                                          'pages':results},indent=2)+'\n')


if __name__=='__main__':
    main()
