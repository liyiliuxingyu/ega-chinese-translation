"""第四章（13.3.3）经过指定点的分支与邻近的分支，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1062 as prior

MARKS = prior.MARKS + ((1066, '经过指定点的分支与邻近的分支'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1066] = (5101, 4354)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1066, Path(__file__).with_name('after1066.csv'), 18),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
