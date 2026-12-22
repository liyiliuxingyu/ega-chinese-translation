"""第四章（15.5.6）的幂等元证明及赋值环的秩，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1118 as prior

MARKS = prior.MARKS + ((1122, '泛纤维的幂等元与闭纤维'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1122] = (5187, 4429)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1122, Path(__file__).with_name('after1122.csv'), 19),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
