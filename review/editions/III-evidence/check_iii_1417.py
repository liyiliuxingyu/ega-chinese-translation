"""复核第三卷存在性定理中的支集与分离条件。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1413 as prior

MARKS = prior.MARKS + ((1417, '在交上这两个模分别给出一维的$K((t))$-向量空间和零空间'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1417] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1417', {1417:7}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
