"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1525 as prior

EDITS = prior.EDITS + ((1529, 'after1529.csv', '4a3dcb6d2af0c4d12b6b9c61bef02420fe6d5460f9088b770c0bba2427e2c1cf'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
