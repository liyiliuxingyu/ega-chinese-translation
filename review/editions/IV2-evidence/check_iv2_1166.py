"""第四章（7.5.4，i、iv）几何约化、局部整与指定余维内的正则性。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1162 as prior

STAGES = prior.STAGES + ((1166, 'after1166.csv', '48b1bda21501543a29ffc425fed54efd9163301e94c9913f16643a743363e704'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
