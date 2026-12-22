"""复查第一卷目录的题名、原页、章号和索引术语。输入 R912 或以后独立排印源码。"""
from pathlib import Path
import argparse
import csv
import re
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import verify_i


def verify(tex, terms):
    correct = verify_i.audit(tex, terms)
    edition = re.search(r'\\hypersetup\{pdftitle=\{代数几何基础·第一卷 R([0-9]+)\}', tex)
    if int(edition[1]) < 912:
        raise ValueError('完整的 52 处题名和原页对读需要 R912 或后来的第一卷')
    if (correct['contents'], correct['notation'], correct['terminology']) != (128, 94, 254):
        raise ValueError('三表行数')

    def reject(s, glossary, problem):
        try:
            verify_i.audit(s, glossary)
        except ValueError:
            return
        raise ValueError('未检出' + problem)

    prefix, section = tex.split('% BEGIN original_contents.tex', 1)
    for issue, first, alt in (
        ('页码显示不符', r'\hyperlink{orig:I:80}{80}', r'\hyperlink{orig:I:80}{81}'),
        ('页码目标不符', r'\hyperlink{orig:I:80}{80}', r'\hyperlink{orig:I:81}{80}'),
        ('原页链接漏排', r'\hyperlink{orig:I:104}{104}', '104'),
        ('题名误指', r'\hyperlink{heading:1:3}', r'\hyperlink{heading:1:4}'),
        ('章号有误', r'\hyperlink{heading:1:1}', r'\hyperlink{heading:0:1}'),
        ('漏掉最后一批的页码链接', r'\hyperlink{orig:I:169}{169}', '169'),
    ):
        if first not in section:
            raise ValueError('找不到测试字段 ' + first)
        reject(prefix + '% BEGIN original_contents.tex' + section.replace(first, alt, 1), terms, issue)

    with tempfile.TemporaryDirectory() as td:
        with terms.open(encoding='utf-8-sig', newline='') as f:
            rows = list(csv.reader(f))
        (target,) = [r for r in rows[1:] if r[2] == 'I 原印 223 第 18 项']
        target[1] = '环的幂零根'
        changed = Path(td) / 'terms.csv'
        with changed.open('w', encoding='utf8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(rows)
        reject(tex, changed, '雅各布森根误作幂零根')
    print('第一卷三表及七种错误样本核验通过。')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tex', type=Path)
    cli.add_argument('--terms', type=Path, default=Path(verify_i.__file__).with_name('terms.csv'))
    options = cli.parse_args()
    verify(options.tex.read_text('utf8'), options.terms)
