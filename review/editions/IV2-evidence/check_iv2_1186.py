"""第四章（7.5.4，i）开性和正则元提升两条件的反例与沿用传递性时的特征零结论。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1182 as prior

STAGES = prior.STAGES + ((1186, 'after1186.csv', '9e9b593cb809bb657fbe0403ed3088312007086d16181ff55d4204ac1ada3b31'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
