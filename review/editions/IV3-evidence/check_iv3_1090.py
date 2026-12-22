"""第四章（15.7.5）局部谱与开邻域的固有性判据，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1086 as prior

MARKS = prior.MARKS + ((1090, '赋值环判据与开邻域'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1090] = (5136, 4384)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1090, Path(__file__).with_name('after1090.csv'), 18),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
