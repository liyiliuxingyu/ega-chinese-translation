"""第四章（7.5.4，i）沿用通约时混合特征下的剩余域充分条件。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1190 as prior

STAGES = prior.STAGES + ((1194, 'after1194.csv', '4a5f818de9bd78adfaa81d9e93906ccf74e163c0a86c264c31566364b314d8c4'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
