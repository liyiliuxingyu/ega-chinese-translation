"""第四章（7.5.8）任意第二剩余域下完备张量积约化或为整环的判据。与 R984 的原表及历次增量表、检查程序同目录。"""
import check_iv2_1158 as base
import check_iv2_1178 as prior

STAGES = prior.STAGES + ((1182, 'after1182.csv', 'fccad3f9f98c7b61ceb3ccbd5de73ef4b69b82b8167e797e51659898b14b1bdf'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
