"""第四章（11.8.1）与（15.2.2）任意约化底上的赋值判据，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1034 as prior

MARKS = prior.MARKS + ((1038, '约化局部环与全体赋值环'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1038] = (5066, 4319)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1038, Path(__file__).with_name('after1038.csv'), 18),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
