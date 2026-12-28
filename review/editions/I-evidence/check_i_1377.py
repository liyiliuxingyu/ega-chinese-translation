"""逐项复核第一卷的进拓扑与预进拓扑。与原表及前各轮增补同目录。"""
import check_i_1016 as base
import check_i_1373 as previous

STEPS = dict(previous.STEPS)
STEPS[1377] = ('这里两种称呼照录。即使底环是进制环', 5, {'61', '116', '186', '202'}, 2782, 2699)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
