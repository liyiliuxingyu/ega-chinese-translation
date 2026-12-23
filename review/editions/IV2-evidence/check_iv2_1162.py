"""第四章（7.5.4，ii）纤维模的深度、余深度和张量积的诺特性。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1158 as prior

STAGES = prior.STAGES + ((1162, 'after1162.csv', 'f9efcec49b0ec9fb726845cb1bd22ddd2d64fd05725bb8f8a71ae401fc815fc8'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
