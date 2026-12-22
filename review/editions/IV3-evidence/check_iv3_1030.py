"""第四章（12.2.3，vi）模去一个元素所失的一维分支，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1026 as prior

MARKS = prior.MARKS + ((1030, '一维分支的长度与交模'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1030] = (5057, 4310)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1030, Path(__file__).with_name('after1030.csv'), 14),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
