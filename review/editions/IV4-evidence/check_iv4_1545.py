"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1541 as prior

EDITS = prior.EDITS + ((1545, 'after1545.csv', '197ae93758ef42f27818427d28107e5f3a694ce702664fae27f9e83a3dcd4f18'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
