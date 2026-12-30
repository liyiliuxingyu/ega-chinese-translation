"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1445 as prior

EDITS = prior.EDITS + ((1449, 'after1449.csv', '7467da35ebbde58dfdd0ead964fa64c75c9e614bb63a916712563d6b61f98a0e'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
