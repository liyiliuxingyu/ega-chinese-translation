"""第四章（15.1.1）普通长度的上界及取等条件，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1126 as prior

MARKS = prior.MARKS + ((1130, '离散赋值环的剩余域与长度上界'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1130] = (5202, 4443)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1130, Path(__file__).with_name('after1130.csv'), 27),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
