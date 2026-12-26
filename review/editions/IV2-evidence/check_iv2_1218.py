"""第四章（4.5.20）文献 [38] 的注脚定位与闭点粘合的泛性质。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1214 as prior

STAGES = prior.STAGES + ((1218, 'after1218.csv', '7ec8e6b80073ff023ed7c93cac7f3127a786b78d38b6f00d17a066c0d582b6ee'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
