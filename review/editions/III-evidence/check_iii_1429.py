"""复核第三卷完备化与各阶的核。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1425 as prior

MARKS = prior.MARKS + ((1429, '另一方面，各阶余核都等于$L$，过渡映射均为恒等映射。'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1429] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1429', {1429:3}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
