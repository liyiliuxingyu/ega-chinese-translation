"""复核第三卷比较定理的四处预进拓扑及（4.1.7.12）原引倒号。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1389 as prior

MARKS = prior.MARKS + ((1393, '本页定义分次模$N$时原引（4.7.1.8）'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1393] = 4160
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1393', {1393:4}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
