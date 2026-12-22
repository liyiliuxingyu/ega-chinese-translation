"""第四章（10.4.14，ii）正则概形上满的根式双有理自态射，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1050 as prior

MARKS = prior.MARKS + ((1054, '正则概形上高度增加的双有理自态射'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1054] = (5087, 4340)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1054, Path(__file__).with_name('after1054.csv'), 16),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
