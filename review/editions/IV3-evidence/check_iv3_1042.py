"""第四章（12.2.3，vi）几何约化纤维模的肯定情形，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1038 as prior

MARKS = prior.MARKS + ((1042, '分支泛点处普遍开与几何约化'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1042] = (5073, 4326)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1042, Path(__file__).with_name('after1042.csv'), 24),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
