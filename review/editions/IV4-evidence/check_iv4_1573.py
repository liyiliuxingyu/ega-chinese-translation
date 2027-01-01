"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1569 as prior

EDITS = prior.EDITS + ((1573, 'after1573.csv', 'e48388d057688217f49b288d797c8d4c141d5a653dd9f313f777849cfeaf22f4'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
