"""复核第三卷点上预进拓扑、分离性与消失范围。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1393 as prior

MARKS = prior.MARKS + ((1397, '因而对于$\\mm_y$-预进拓扑是分离的'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1397] = 4160
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1397', {1397:1}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
