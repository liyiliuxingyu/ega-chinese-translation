"""第二卷（6.5.6–7）范数识别单位的条件及其对丰沛性的应用。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1222.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1222
"""
import check_ii_1024 as base
import check_ii_1028 as prior

STEPS = dict(prior.STEPS)
STEPS[1222] = ('译者补证（由范数检验单位，待外审）。', 39, 3119, 1005,
               'f96459dae12d43d82cee904b3cc47ab461327f902b2156c8b337891778373096')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
