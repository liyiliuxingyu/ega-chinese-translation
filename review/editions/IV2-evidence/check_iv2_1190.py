"""第四章（7.5.4，i）沿用传递性和下降时的等特征结论。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1186 as prior

STAGES = prior.STAGES + ((1190, 'after1190.csv', '1500e3712deea5e4efb9af0679a6cf1ca0158127076900aa6f32e05fff33df36'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
