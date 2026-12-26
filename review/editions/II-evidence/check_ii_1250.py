"""第二卷（8.11.7）收缩的唯一性与补集上的同构。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1250.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1250
"""
import check_ii_1024 as base
import check_ii_1246 as prior

STEPS = dict(prior.STEPS)
STEPS[1250] = ('译者补证（由补集上的同构推出收缩的唯一性，待外审）。', 36, 3168, 1009,
               'ce2a2d33443abfe1124ef03e1d28d50d2cd5bb95d0d12006b33fa23f6d44e40f')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
