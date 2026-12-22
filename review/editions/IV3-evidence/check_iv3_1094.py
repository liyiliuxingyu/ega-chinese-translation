"""第四章（15.7.4）闭包的极大点与赋值环判据，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1090 as prior

MARKS = prior.MARKS + ((1094, '闭包的极大点和局部谱'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1094] = (5143, 4390)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1094, Path(__file__).with_name('after1094.csv'), 21),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
