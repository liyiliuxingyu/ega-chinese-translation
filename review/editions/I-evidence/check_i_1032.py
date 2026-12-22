"""增核第一卷有理函数层的拉回。
复验请在仓库根目录执行
python review/editions/I-evidence/check_i_1032.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1032
"""
import check_i_1016 as base

STEPS = dict(base.STEPS)
STEPS[1032] = ('有理函数层的拉回，待外审',15,{'162'},2782,2699)


def verify(book,strict=False,sources=None,required=None):
    base.check(book,strict,sources,required,STEPS)


if __name__=='__main__':
    base.main(verify)
