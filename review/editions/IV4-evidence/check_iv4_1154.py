"""第四章（21.12.14，iv）闭纤维条件不能推出条件（W）。与 R990 的原表及历次增量表、检查程序同目录。"""
import check_iv4_1146 as base
import check_iv4_1150 as prior

STAGES = prior.STAGES + ((1154, 'after1154.csv', '524f31657ef37d9e32b2bfdefbef60a30e2354ff6554d6701102ca870ad2113c'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
