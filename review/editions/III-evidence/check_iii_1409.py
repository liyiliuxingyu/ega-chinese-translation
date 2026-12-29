"""复核第三卷剩余域上的单射性和完备化的邻域判据。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1405 as prior

MARKS = prior.MARKS + ((1409, '这里无须假设目标模的滤过分离。'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1409] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1409', {1409:6}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
