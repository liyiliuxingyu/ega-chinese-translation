"""复核第三卷有限形式态射的拓扑条件。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1409 as prior

MARKS = prior.MARKS + ((1413, '若这层拟凝聚，则后一个模应为$B_t=K((t))$，矛盾。'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1413] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1413', {1413:2}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
