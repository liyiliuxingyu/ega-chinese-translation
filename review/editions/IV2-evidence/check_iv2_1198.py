"""第四章（7.5.4，i）沿用传递性和下降时混合特征一般情形的补证尝试。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1194 as prior

STAGES = prior.STAGES + ((1198, 'after1198.csv', '302a5d3950c69337397edff59b2dd511610f64ddf6c2371e550ca7a02366d12a'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
