"""复验第四章第三分册的校读记录，连同前次程序与表格使用。"""
from pathlib import Path
import hashlib
import check_iv3_998 as base
import check_iv3_more_1485 as prior

MARKS = prior.MARKS + ((1489, '粘合后的概形纤维'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1489] = prior.TOTAL[1485]
TABLE = Path(__file__).with_name('after1489.csv')
SUPPLEMENTS = prior.SUPPLEMENTS + ((1489, TABLE, 9),)

base.require(hashlib.sha256(TABLE.read_text('utf-8-sig').encode()).hexdigest() ==
             '7804bde1e59f32c17bdd72d4ddb317897174e0086a540e3c924ed7ac46971bdc', 'R1489 增补表指纹不符')


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
