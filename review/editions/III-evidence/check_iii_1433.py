"""复核第三卷秩不等式与三维正则局部环。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1429 as prior

MARKS = prior.MARKS + ((1433, '每个未保留的基向量仅出现一次'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1433] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1433', {1433:3}),)


def check_relations():
    """逐个列出参数单项式，核对证明中的关系数和可作主元的系数。"""
    def monomials(q):
        return {(i, j, q-i-j) for i in range(q+1) for j in range(q+1-i)}

    for r in range(1, 33):
        inputs = monomials(r)
        first, relations = {}, {}
        for u in sorted(inputs):
            for j in range(3):
                w = tuple(e + int(i == j) for i, e in enumerate(u))
                previous = first.setdefault(w, (u, j))
                if previous != (u, j):
                    relations[u, j] = previous
        if set(first) != monomials(r+1):
            raise ValueError(('次一级单项式不全', r))
        if set(first.values()) & set(relations) or not set(relations.values()) <= set(first.values()):
            raise ValueError(('选出的主元重叠', r))
        for (u, i), (v, j) in relations.items():
            if any(u[h] + (i == h) != v[h] + (j == h) for h in range(3)):
                raise ValueError(('差不在核中', r, u, i, v, j))
        if len(relations) != r*(r+2) or (len(relations) > len(inputs)) != (r > 1):
            raise ValueError(('关系数或不等号错误', r))
        if r == 2 and (len(inputs), len(first), len(relations)) != (6, 10, 8):
            raise ValueError('二次单项式检验失败')


def verify(book, strict=False, sources=None, required=None):
    check_relations()
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
