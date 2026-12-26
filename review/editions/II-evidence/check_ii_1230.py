"""第二卷（2.8.8）移次比较同态的逐次判据。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1230.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1230
"""
import check_ii_1024 as base
import check_ii_1226 as prior

STEPS = dict(prior.STEPS)
STEPS[1230] = ('译者补证（固定环同态时的移次比较，待外审）。', 21, 3127, 1005,
               '75402828b9d7b18b1e8bba667728b75ce7bdfb300281efe32bf6c7a80f7bb4f9')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
