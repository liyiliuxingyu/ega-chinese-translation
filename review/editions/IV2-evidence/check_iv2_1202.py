"""第四章（7.5.4，ii）纤维模作用环的逐点诺特性与对角点公式。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1198 as prior

STAGES = prior.STAGES + ((1202, 'after1202.csv', '5de15b1d36aa8bb9c9a95ae11909656b971d1c35c935b79f7d1c61cbb888b088'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
