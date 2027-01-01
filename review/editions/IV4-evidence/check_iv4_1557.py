"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1553 as prior

EDITS = prior.EDITS + ((1557, 'after1557.csv', '0554fc695faa2b9dd373581c49fab6a0088ab992a37ab04a67ee3b1537a9097e'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
