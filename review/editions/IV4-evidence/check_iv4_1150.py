"""第四章（21.12.14，v）分歧集的纯性与平展开集的仿射性。与 R990 的原表及历次增量表、检查程序同目录。"""
import check_iv4_1146 as base
import check_iv4_1146 as prior

STAGES = prior.STAGES + ((1150, 'after1150.csv', 'c28736a02fef58e8077ce3fecaa984932c1285636c95f152ef3d387e4340aca8'),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, STAGES, required)


if __name__ == '__main__':
    base.main(verify)
