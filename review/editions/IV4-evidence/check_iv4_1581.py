"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1577 as prior

EDITS = prior.EDITS + ((1581, 'after1581.csv', 'c8640bf55f0b0b55c24b5e6a849eaeeb47f0e4ad54ef77bbc445e6f4c74d1b06'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
