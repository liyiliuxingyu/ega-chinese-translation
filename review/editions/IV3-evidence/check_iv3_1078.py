"""第四章（15.6.4）任意底上的局部有限表示情形，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1074 as prior

MARKS = prior.MARKS + ((1078, '局部有限表示与所选连通分支'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1078] = (5116, 4368)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1078, Path(__file__).with_name('after1078.csv'), 23),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
