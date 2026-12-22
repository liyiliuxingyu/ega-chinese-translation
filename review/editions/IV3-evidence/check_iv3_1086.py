"""第四章（15.6.8）与（15.6.9）的局部有限型情形，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1082 as prior

MARKS = prior.MARKS + ((1086, '所选连通分支的固有性'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1086] = (5130, 4382)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1086, Path(__file__).with_name('after1086.csv'), 17),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
