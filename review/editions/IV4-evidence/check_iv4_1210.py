"""第四章（21.14.4，iv）与 Seshadri 关于乘积上除子的证明。与 R990 的原表及历次增量表、检查程序同目录。"""
import check_iv4_1146 as base
import check_iv4_1170 as prior

STAGES = prior.STAGES + ((1210, 'after1210.csv', '4e3652572182c2f1451ad6c72d795123b50ca8d87fe8a582170bd5b83bd0babb'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
