"""第四章（15.5.7）与（15.5.9，ii）泛化等式和邻域常值性，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1110 as prior

MARKS = prior.MARKS + ((1114, '泛化上的等式与邻域上的常值性'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1114] = (5179, 4421)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1114, Path(__file__).with_name('after1114.csv'), 30),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
