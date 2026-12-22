"""第四章（15.2.2.1）任意赋值环上的平坦性引理，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1030 as prior

MARKS = prior.MARKS + ((1034, '任意赋值环上的挠子模'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1034] = (5059, 4312)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1034, Path(__file__).with_name('after1034.csv'), 11),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
