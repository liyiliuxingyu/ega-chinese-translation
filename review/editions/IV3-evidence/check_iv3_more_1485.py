"""复验第四章第三分册的校读记录，连同前次程序与表格使用。"""
from pathlib import Path
import hashlib
import check_iv3_998 as base
import check_iv3_1142 as prior

MARKS = prior.MARKS + ((1485, '半局部性与根的幂零性'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1485] = prior.TOTAL[1142]
TABLE = Path(__file__).with_name('after1485.csv')
SUPPLEMENTS = prior.SUPPLEMENTS + ((1485, TABLE, 7),)

base.require(hashlib.sha256(TABLE.read_text('utf-8-sig').encode()).hexdigest() ==
             '735a3322fb81f711901ce33daafe25deef2968a2545b7b7fe25a53643ba3ba5f', 'R1485 增补表指纹不符')


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
