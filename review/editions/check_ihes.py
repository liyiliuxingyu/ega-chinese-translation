"""核查第五章 IHÉS 馆藏链接，默认离线。--online 另取各件的 PDF 文件头。"""
import argparse
import csv
from pathlib import Path
import re
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
BASE = 'https://repo-archives.ihes.fr/FONDS_GROTHENDIECK_ILLUSIE/'
LINK = re.compile(r'https?://repo-archives\.ihes\.fr/[^)\s<>\]"]+')


def inventory():
    data = {}
    with (HERE / 'ihes.csv').open(encoding='utf-8-sig', newline='') as file:
        for row in csv.DictReader(file):
            doc = row['档号']
            url = row['文件地址']
            if (not re.fullmatch(r'FG_IL_4_EGA5(?:_\d+)+', doc)
                    or not url.startswith(BASE) or not url.endswith('/' + doc + '.pdf')
                    or url in data or not re.fullmatch(r'[0-9a-f]{64}', row['文件SHA256'])):
                raise ValueError(doc)
            data[url] = (int(row['文件总面数']), int(row['文件字节数']))
    if len(data) != 36 or sum(a for a, _ in data.values()) != 318:
        raise ValueError('馆藏清单的件数或面数改变')
    return data


def check_link(url, data):
    path, sep, anchor = url.partition('#')
    if path not in data:
        raise ValueError(url)
    if sep and (not re.fullmatch(r'page=[1-9]\d*', anchor)
                or int(anchor[5:]) > data[path][0]):
        raise ValueError(url)


def check_notes(items, data):
    n = 0
    for path, _, lines in items:
        for no, line in enumerate(lines, 1):
            hits = LINK.findall(line)
            try:
                if len(hits) != line.count('repo-archives.ihes.fr'):
                    raise ValueError(line)
                for url in hits:
                    check_link(url, data)
                    n += 1
            except ValueError as exc:
                raise ValueError(f'{path.name} 第 {no} 行 {exc}') from exc
    return n


def online(data):
    for path, (_, size) in data.items():
        req = Request(path, headers={'Range': 'bytes=0-10', 'User-Agent': 'EGA-link-check/1.0'})
        with urlopen(req, timeout=35) as res:
            if res.status == 206:
                valid = res.headers.get('Content-Range') == f'bytes 0-10/{size}'
            else:
                valid = res.status == 200 and res.headers.get('Content-Length') == str(size)
            if not valid or not res.read(11).startswith(b'%PDF-'):
                raise ValueError(path)
    print(f'PDF 文件头及服务器所报长度相符 {len(data)} 件，未下载全文')


if __name__ == '__main__':
    from catalogue import records
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    index = inventory()
    print('校记中核过馆藏链接', check_notes(records(HERE), index))
    if args.online:
        online(index)
