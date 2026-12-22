"""第四章（15.4.3）保持原靶的条件及变元个数，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1122 as prior

MARKS = prior.MARKS + ((1126, '仿射邻域的逆紧性与变元个数'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1126] = (5193, 4435)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1126, Path(__file__).with_name('after1126.csv'), 18),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
