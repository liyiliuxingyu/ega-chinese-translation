"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1473 as prior

EDITS = prior.EDITS + ((1477, 'after1477.csv', '0190f3f8d8ce77ef24ae0d851551ba2f577b7e16b569ad216fe68deb6ff39ae3'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
