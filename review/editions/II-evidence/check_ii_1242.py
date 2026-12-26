"""第二卷（8.7.5）至（8.7.7）顶点的逆像与到爆破的典范态射。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1242.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1242
"""
import check_ii_1024 as base
import check_ii_1238 as prior

STEPS = dict(prior.STEPS)
STEPS[1242] = ('译者补证（顶点的余法层与典范态射的定义域，待外审）。', 30, 3145, 1008,
               'e0b1f9a1d938ae097d6f3adc780bfcb2aa458b9552efe2af2fdbb4358cc8316e')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
