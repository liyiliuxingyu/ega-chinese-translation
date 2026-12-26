"""第四章（7.5.4，ii）纤维模在对角点完备化时的限制。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1202 as prior

STAGES = prior.STAGES + ((1206, 'after1206.csv', '6f4f21c6b53261ffd530d855244388b33de69072cbcb080ec28a9fcc5eecce1e'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
