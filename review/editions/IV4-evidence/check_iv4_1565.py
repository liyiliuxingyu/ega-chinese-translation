"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1561 as prior

EDITS = prior.EDITS + ((1565, 'after1565.csv', 'a17139f3963ae801c41171e3b8ae2bee977d80873c907ffe1b5b8ba9a5bee207'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
