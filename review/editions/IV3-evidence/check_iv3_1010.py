"""第四章（9.4.9）任意纤维上逐茎挠与无挠的可构造性，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1006 as prior

MARKS = prior.MARKS + ((1010, '任意纤维上的逐茎判据'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1010] = (5039, 4292)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1010, Path(__file__).with_name('after1010.csv'), 20),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
