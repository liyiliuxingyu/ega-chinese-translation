"""R1346 附注 4 补证的小规模枚举。以 Python 3.9 或更高版本运行。

索引自零起，权仍用自一起算的行列号。枚举包括全部重复因子及
非基单项式的每种展开，检查所选项的系数为一及其余贡献的权。
表中四参数依次为源秩、靶秩、秩界和次数上限。此验算不代替一般证明。
"""
from itertools import combinations_with_replacement as mons, product
from collections import Counter
from math import comb

def weight(key):
    return sum((i+1)*(j+1) for i,j in key)
def color(key):
    ans=[]
    for k,(i,j) in enumerate(key):
        h=max([ans[u]+1 for u,(x,y) in enumerate(key[:k]) if x<i and y<j]+[0])
        ans.append(h)
    return tuple(ans)
def dest(key,h):
    return tuple(sorted((i,v) for (i,j),v in zip(key,h))),tuple(sorted((v,j) for (i,j),v in zip(key,h)))
def check(p,q,n,d):
    size=last=tot=other=0
    for degree in range(d+1):
        good={}
        allm=list(mons(product(range(q),range(p)),degree))
        for m in allm:
            h=color(m)
            if max(h,default=-1)<n:
                term=dest(m,h)
                assert term not in good
                good[term]=m
        count=Counter()
        for m in allm:
            for h in product(range(n),repeat=degree):
                t=dest(m,h)
                tot+=1
                if t in good:
                    if good[t]==m:
                        count[t]+=1
                    else:
                        assert weight(m)>weight(good[t])
                        other+=1
        assert count==Counter({k:1 for k in good})
        if n==1: assert len(good)==comb(degree+p-1,p-1)*comb(degree+q-1,q-1)
        if n==p-1 and p==q: assert len(good)==len(allm)-(comb(degree-p+p*p-1,p*p-1) if degree>=p else 0)
        size+=len(good)
        last=len(good)
    print((p,q,n,d),'pivots',size,'highest',last,'terms',tot,'strictly larger',other)
    return size, other


if __name__ == '__main__':
    checks = {(2,3,1,8):(1155,1848), (3,3,2,6):(4785,7923),
              (3,4,2,5):(5863,8551), (4,4,3,4):(4844,5273),
              (3,2,0,6):(1,0)}
    if not __debug__:
        raise RuntimeError("请勿使用 -O 选项")
    for pqnd, expected in checks.items():
        assert check(*pqnd) == expected
    print('R1346 已复算', sum(v[0] for v in checks.values()), '个所选项。')
