"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1477 as prior

EDITS = prior.EDITS + ((1481, 'after1481.csv', 'e5c46669172165b6e9aa7afa6a4697f4c7264e0fa2ded7c91e2e0824dbacc951'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
