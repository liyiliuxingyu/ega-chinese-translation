"""追踪第五章非超平面稿的页标和互引，自 R1528 起兼核超平面稿。与 R1068 待核表并用，原表及行号不变。"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from check_nonh_gaps import BLANK, HERE, check_rows, check_tex, require, sha
import delta
import volumes

ORIGINAL = '25d5386702d0620ac7f137f94cdf6a8ce4ec5fa027b8648032cc555610c7dd4a'


def section(book):
    start = book.index(r'\renewcommand{\newscope}{V-S}')
    sep = book.index(r'\renewcommand{\newscope}{V-H}', start)
    second = book.index(r'\renewcommand{\newscope}{V-L}', sep)
    endmark = '% END continuations/v28_deleted_addenda.tex'
    stop = book.index(endmark, second)
    t = book[start:sep] + book[second:stop] + endmark + '\n'
    return t


def hyperplanes(book):
    a = book.index(r'\renewcommand{\newscope}{V-H}')
    return book[a:book.index(r'\renewcommand{\newscope}{V-L}', a)]


def marker(key):
    return r'\hypertarget{' + key + '}{}'


def order(t):
    return re.findall(r'\\hypertarget\{(leaf:[^{}]+|vl:coll:153)\}\{\}', t)


def examine(book, initial, index, pairs, is_volume=False, extract=section):
    t = extract(book)
    require(order(initial) == order(t), '原页次序、数目及补录页标')
    locations = {}
    for k, row in index.items():
        if k in BLANK:
            continue
        tag = marker(row['页标'])
        require(t.count(tag) == 1, k + ' 页标')
        if k in pairs:
            require(tag + marker(index[pairs[k]]['页标']) in t, k + ' 同叶')
        if row['另见页标']:
            require(t.count(marker(row['另见页标'])) == 1, k + ' 补录')
        locations[k] = 1 + t.count('\n', 0, t.index(tag))
    dest = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', book))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', book))
    piece = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', book)
    for scope, data in zip(piece[1::2], piece[2::2]):
        dest.update('new:' + scope + ':' + n for n in re.findall(r'\\ega[ps]\{([\d.]+)\}', data))
    for n, a, b in ((0, 'text/ch0_01_07.tex', 'text/ch1.tex'),
                    (1, 'text/ch1.tex', 'text/ch2.tex'),
                    (2, 'text/ch2.tex', 'text/ch3_01_05.tex'),
                    (3, 'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex')):
        if is_volume:
            continue
        part = book[book.index('% BEGIN ' + a):book.index('% BEGIN ' + b)]
        dest.update('para:' + str(n) + ':' + k
                    for k in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', part))
    dest.update('errIII:' + k for k in re.findall(r'\\errIII\{(\d+)\}', book))
    checks = {'links': re.findall(r'\\hyperlink\{([^{}]+)\}', t),
              'refs': re.findall(r'\\hyperref\[([^\]]+)\]', t),
              'targets': re.findall(r'\\hypertarget\{([^{}]+)\}', t),
              'labels': re.findall(r'\\label\{([^{}]+)\}', t)}
    bad = [k for k in checks['links'] + checks['targets'] if dest[k] != 1]
    bad += [k for k in checks['refs'] + checks['labels'] if labels[k] != 1]
    require(not bad, bad)
    checks['bad'] = bad
    for env in ('tikzcd', 'tikzpicture'):
        require(t.count(r'\begin{' + env + '}') == t.count(r'\end{' + env + '}')
                == initial.count(r'\begin{' + env + '}'), env)
    counts = {k: len(v) for k, v in checks.items()}
    if extract is hyperplanes:
        print('超平面稿行数 %d，页标 %d。' % (t.count('\n'), len(order(t))), counts)
    else:
        print('节选行数 %d，页标 %d，双扫 %d 对。' % (t.count('\n'), len(locations), len(pairs)), counts)
    return dict(sha256=sha(t.encode()), lines=locations, references=counts)


def check(stage, initial, raw, release=None):
    require(sha(initial.encode()) == ORIGINAL, 'R1068 历史合并稿')
    info = json.loads((HERE / 'nonh-gaps-1068.json').read_text('utf-8-sig'))
    index, pairs = check_rows(HERE, info, HERE / 'nonh-coverage-822.csv')
    check_tex(initial, index, pairs, info)
    start = expected = section(initial)
    changes = []
    # 自 R1278 起，射影丛稿另在 4k+2 的阶段校订。两组增量须按原次序交错重放。
    last = int(stage[1:])
    regular = range(1072, last + 1, 4)
    # 第 2.3 件续页沿用同一间隔，R1386 起继续核对有序集引理等段。
    supplementary = range(1278, last + 1, 4)
    # 自 R1403 起，补充手稿也使用 4k+3 的批次，按提交次序合并复验。
    manuscripts = range(1403, last + 1, 4)
    # R1528 起同一批次序列也用于超平面稿。先从同一核定本重放该稿的历次修改。
    vh_changes = []
    if last >= 1528:
        vh = hyperplanes(initial)
        for step in range(1071, 1400, 4):
            name = 'r' + str(step)
            vh = delta.apply(vh, name)
            vh_changes.append(name)
        vh_order = order(vh)
        require(len(vh_order) == 388 and len(set(vh_order)) == 388, '超平面稿原页标')
    for step in sorted((*regular, *supplementary, *manuscripts)):
        name = 'r' + str(step)
        if step >= 1528:
            patches = json.loads((HERE / (name + '.json')).read_text('utf8'))
            require(patches, name + ' 无校订记录')
            anchor = patches[0]['anchor']
            require(vh.count(anchor) + expected.count(anchor) == 1, name + ' 起点须唯一')
            if anchor in vh:
                vh = delta.apply(vh, name)
                vh_changes.append(name)
                continue
        expected = delta.apply(expected, name)
        changes.append(name)
    require(section(raw) == expected, '核定节选与各次校订不符')
    # R1208 是线丛补例的交换图，R1286 是射影丛之间态射的手添三角形。
    # R1348 另稿命题 5 的页边手补有两个相接的笛卡尔方块，合成一图。
    diagrams = 5 + sum(name in changes for name in ('r1208', 'r1286', 'r1348'))
    if 'r1352' in changes:
        diagrams += 3  # 第 2.2 件的结构态射图、原图 D 与补正图。
    if 'r1354' in changes:
        diagrams += 2  # 第 2.2 件的图 D′ 及补正图。
    if 'r1362' in changes:
        diagrams += 1  # 第 2.3 件第 2 面及校记。
    if 'r1366' in changes:
        diagrams += 3  # 第 2.3 件第 4 面及校记。
    if 'r1376' in changes:
        diagrams += 4  # 第 2.3 件第 11、13 面的关联图、嵌入与两组正合列。
    illustrations = 1
    if 'r1378' in changes:
        # 第 2.3 件第 14 面的换底图、无字草图、两幅行间小图及补证方块。
        diagrams += 4
        illustrations += 1
    if 'r1382' in changes:
        # 第 2.3 件第 16 面的共同表示、满同态三角及补证的直和分解图。
        diagrams += 3
    if 'r1390' in changes:
        # 第 2.3 件第 20 面的浸入三角图和相对微分图。
        diagrams += 2
    if 'r1394' in changes:
        # 第 3.4 件第 1 面的线性束与奇异点关联图。
        diagrams += 1
    if 'r1400' in changes:
        # 第 3.4 件第 4 面的两次闭浸入。
        diagrams += 1
    if 'r1402' in changes:
        # 第 3.4 件第 2 面上方的上同调图。
        diagrams += 1
    if 'r1403' in changes:
        # 第 3.5 件第 2 面的四角连线图。
        diagrams += 1
    if 'r1404' in changes:
        # 第 3.5 件第 4 面补证中的截面逆像方块。
        diagrams += 1
    if 'r1406' in changes:
        # 第 3.5 件第 3 面的三箭头图、双竖图及框内图。
        diagrams += 3
    if 'r1407' in changes:
        # 第 3.5 件第 5 面补证中的连续换底方块。
        diagrams += 1
    if 'r1412' in changes:
        # 第 4.1 件第 2 面的长列两段、参数空间图、两列比较、长正合列比较与左下四项。
        diagrams += 6
    if 'r1415' in changes:
        # 第 4.2 件第 2、3 面的扩张图、删图和一次扩张群比较图。
        diagrams += 3
    if 'r1416' in changes:
        # 第 4.2 件第 4 面的核与虚线提升图。
        diagrams += 1
    if 'r1418' in changes:
        # 第 4.2 件第 6 面的指定乘法商方块和扩张类方块。
        diagrams += 2
    if 'r1419' in changes:
        # 第 4.2 件第 7 面定理中第一条件的交换方块。
        diagrams += 1
    if 'r1423' in changes:
        # 第 4.2 件第 11 面余法层与局部自由性的两条引线。
        diagrams += 1
    if 'r1424' in changes:
        # 第 4.2 件第 13 面圈内两箭头、第 14 面左边两幅图。
        diagrams += 3
    if 'r1427' in changes:
        # 第 4.2 件第 16 面左旁图。保留两处包含号、粗斜箭头及右边两竖线。
        diagrams += 1
    if 'r1430' in changes:
        # 第 4.2 件第 18 面左侧铅笔图。按可见线段重绘，上部淡字以省略号标出。
        illustrations += 1
    if 'r1431' in changes:
        # 第 4.3 件第 2 面。乘积、截面、扭子三组图，各有结构图和复形图。
        diagrams += 6
    if 'r1434' in changes:
        # 第 4.3 件第 4 面。中部折角、右侧同态和小图、左下双线与坐标、右下折列。
        diagrams += 5
        illustrations += 1
    if 'r1435' in changes:
        # 第 4.3 件第 5 面。两排箭头、框内配对、上部与下部的坐标图。
        diagrams += 2
        illustrations += 2
    if 'r1436' in changes:
        # 第 4.3 件第 6 面上部的两投影、对角及下部的扩张图。
        diagrams += 2
    if 'r1439' in changes:
        # 第 6.1 件第 1 面左侧的正规化态射以及两列结构层。
        diagrams += 1
    if 'r1443' in changes:
        # 第 6.1 件第 4 面框中公式及从分支数修正项垂下的引线。
        illustrations += 1
    if 'r1444' in changes:
        # 第 6.1 件第 5 面双次数公式的方框和指向框外批语的箭头。
        illustrations += 1
    if 'r1456' in changes:
        # 第 6.3 件第 2 面中央的单箭头及译者补证中左右作用的两个方块。
        diagrams += 3
    if 'r1458' in changes:
        # 第 6.3 件第 3 面页首的次数同态。
        diagrams += 1
    if 'r1459' in changes:
        # 第 6.3 件第 4 面译者补证中的右乘方块。
        diagrams += 1
    if 'r1464' in changes:
        # 第 6.4 件第 4 面的除子和循环次数三角图。
        diagrams += 1
    if 'r1467' in changes:
        # 第 6.4 件第 6 面的次数同态。
        diagrams += 1
    if 'r1468' in changes:
        # 第 6.4 件第 7 面删稿中的次数同态和除子类映射。
        diagrams += 2
    if 'r1470' in changes:
        # 第 6.4 件第 8 面左边两圈批语与折线箭头。
        illustrations += 1
    if 'r1474' in changes:
        # 第 6.4 件第 11 面旁批的约化、各分支及正规化箭头。
        diagrams += 1
    if 'r1484' in changes:
        # 第 6.5 件第 6 面正规化图及右旁斜线与张量式。
        illustrations += 2
    if 'r1487' in changes:
        # 第 6.5 件第 8 面补证中关联簇的两投影。
        diagrams += 1
    if 'r1491' in changes:
        # 第 6.6 件第 2 面相交曲线与两份椭圆曲线上标点的认同。
        illustrations += 2
    if 'r1507' in changes:
        # 第 1.1 件第 9 面译者校记所附章际依存图。
        illustrations += 1
    if 'r1526' in changes:
        # 第 4.2 件第 13 面两支满射的核及乘法像交换图，译者补证。
        diagrams += 1
    if 'r1572' in changes:
        # 第 3.3 件第 13 面译者另证中双星号态射经过行列式平方根空间的分解。
        diagrams += 1
    if 'r1574' in changes:
        # 第 3.3 件第 14 面边批所指引理的等变平移方块，译者补图。
        diagrams += 1
    if 'r1587' in changes:
        # 第 3.3 件第 18 面奇秩行列式约化的笛卡儿方块，译者补图。
        diagrams += 1
    for env, count in [('tikzcd', diagrams), ('tikzpicture', illustrations)]:
        require(expected.count(r'\begin{' + env + '}') == expected.count(r'\end{' + env + '}') == count, env + ' 图数')
    require(order(start) == order(expected), 'R1068 原页次序')
    result = dict(stage=stage, revisions=changes, raw=examine(raw, expected, index, pairs))
    if vh_changes:
        require(hyperplanes(raw) == vh, '超平面稿与各次校订不符')
        require(order(vh) == vh_order, '超平面稿原页次序')
        result['hyperplanes'] = dict(revisions=vh_changes,
                                     raw=examine(raw, vh, {}, {}, extract=hyperplanes))
    if release is not None:
        book = volumes.paginate(volumes.adjust(raw), stage)
        for key, text in [('single', volumes.collection(book, stage)), ('EGA-V', dict(volumes.split(book, stage))['EGA-V'])]:
            actual = (release / (key + '.tex')).read_text('utf-8-sig')
            require(text == actual, key + ' 排印源码与复排不符')
            result[key] = examine(actual, expected, index, pairs, key == 'EGA-V')
            if vh_changes:
                result['hyperplanes'][key] = examine(actual, vh, {}, {}, key == 'EGA-V', hyperplanes)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', help='如 r1088')
    parser.add_argument('--base', type=Path, help='原始合并稿 R1068，省略时自行重建')
    parser.add_argument('--raw', type=Path, help='本次原始合并稿，省略时自行重建')
    parser.add_argument('--release', type=Path, help='含 single.tex 与 EGA-V.tex 的排印源码目录')
    parser.add_argument('--out', type=Path, help='导出各稿节选行号及互引统计到新文件')
    args = parser.parse_args()
    require(args.stage in volumes.STAGES and int(args.stage[1:]) >= 1068, '版本')
    def load(path, version):
        return path.read_text('utf-8-sig') if path else volumes.assemble(version)[0]
    report = check(args.stage, load(args.base, 'r1068'), load(args.raw, args.stage), args.release)
    if args.out:
        with args.out.open('x', encoding='utf-8', newline='\n') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(args.stage, '逐次校订、同叶定位与互引通过。读法及缺损状态仍须据原件复查。')


if __name__ == '__main__':
    main()
