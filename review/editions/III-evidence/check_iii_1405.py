"""复核第三卷同态模与 Ext 的完备化。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1401 as prior

MARKS = prior.MARKS + ((1405, '既是有限型$A$-模，就关于$\\frJ$-预进拓扑分离且完备'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1405] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1405', {1405:2}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
