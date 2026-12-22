"""增核第三卷秩不等式的两个检验模。
复验请在仓库根目录执行
python review/editions/III-evidence/check_iii_1020.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1020
"""
import check_iii_960 as base
import check_iii_1008 as prior

MARKS = prior.MARKS + ((1020,'秩不等式的两个检验模'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1020] = 4160
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1020', {1020:18}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
