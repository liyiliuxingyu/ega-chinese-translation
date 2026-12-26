"""第四章（7.5.8）可分代数扩张下的完备张量积及仅有可分性时的反例。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1174 as prior

STAGES = prior.STAGES + ((1178, 'after1178.csv', '52e39eac9e8afeaa9f1423f04a7d848a7ef28fd5c057d246b87ae4f07e9861ed'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
