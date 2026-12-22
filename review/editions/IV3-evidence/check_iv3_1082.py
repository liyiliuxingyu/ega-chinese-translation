"""第四章（15.6.6，iii）与（15.6.7）的有限性假设，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1078 as prior

MARKS = prior.MARKS + ((1082, '所选分支的维数与有限表示'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1082] = (5124, 4376)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1082, Path(__file__).with_name('after1082.csv'), 28),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
