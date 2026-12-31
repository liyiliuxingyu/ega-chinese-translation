"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1493 as prior

EDITS = prior.EDITS + ((1497, 'after1497.csv', '78e9db932928c6da58e28115f1e7e826a836220c160583e23dcfaf3286921b4d'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
