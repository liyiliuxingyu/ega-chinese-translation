"""增核第二卷译者补证（无穷远处的限制与一次可逆元，待外审）。
复验请在仓库根目录执行
python review/editions/II-evidence/check_ii_1028.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1028
"""
import check_ii_1024 as base

STEPS = dict(base.STEPS)
STEPS[1028] = ('译者补证（无穷远处的限制与一次可逆元，待外审）。', 29, 3108, 1005,
               'bf7c9656d7c68c6df842cc3ffc3d46ffbd11d9a7c794c101600ba1d89ad5c265')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path,strict,sources,pixels,required,STEPS)


if __name__=='__main__':
    base.main(verify)
