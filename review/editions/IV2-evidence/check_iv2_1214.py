"""第四章（2.7.3，ii）两仿射开集的限制及广中待刊文献辨析。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1206 as prior

STAGES = prior.STAGES + ((1214, 'after1214.csv', '026467dceeb4d809ddde0b7c5a056724777601d91fa3abc518978bc94400373d'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
