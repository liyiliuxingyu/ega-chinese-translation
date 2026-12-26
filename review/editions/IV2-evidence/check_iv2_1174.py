"""第四章（7.5.4，i）、（7.5.8）可分中间域满足有限扩域生成条件时的纤维与完备张量积。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1166 as prior

STAGES = prior.STAGES + ((1174, 'after1174.csv', 'bebe275904251e0679e330c651655396ac8ae1aa7290f1b6fad357a40d490f9f'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
