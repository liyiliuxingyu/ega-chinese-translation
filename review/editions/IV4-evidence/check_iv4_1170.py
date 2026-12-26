"""第四章（18.5.16，i）亨泽尔对上不能提升的二重平展覆盖。与 R990 的原表及历次增量表、检查程序同目录。"""
import check_iv4_1146 as base
import check_iv4_1154 as prior

STAGES = prior.STAGES + ((1170, 'after1170.csv', '7c586519a499362fc70adcb39fa337e7158328d8ae28dc7a5056573ebd813965'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
