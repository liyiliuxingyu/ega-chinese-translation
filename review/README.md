# 逐页译校登记

[仓库首页与各卷下载](https://github.com/liyiliuxingyu/ega-chinese-translation) · [最新检查点](CHECKPOINT.md) · [校记索引](editions/INDEX.md) · [未决问题](editions/QUESTIONS.md)

[主表](pages.csv)覆盖 13 件底本的 2,174 个文件页。译文、原图对照、数学复核和证据分别记录。同一底本的续查可能只涉及一处，详细范围见对应的校记。馆藏补页和重扫页另计入[馆稿对照表](editions/montpellier.csv)。合订稿排印页数不用于换算进度。

## 首轮清点记录

[逐页表](pages.csv) 每行以底本文件名和从 1 起算的文件页定位。页数取自[第 90 版清单](../current/EGA_v90/CORPUS.json)，13 件共 2,174 个文件页，含异本与重叠材料。原印页只在有定位依据时填写。表中 vNN 指 current/EGA_vNN。

译文、对照与数学复核分栏。待核表示尚未在本表建立页级证据，可能已有译稿。旧版回校只表示有旧版记录，接缝页须联读所列版本。第一卷第 98、99 版的交接信息暂作定位参考。本表不据合订本页数推算译校覆盖率。

## 版本检查点

从主线 b7691ad 检查 5 个远端分支、107 个可达提交、13 个标签和两个拉取请求引用。唯一未并入主线的分支 translation/iv3-working-recovery 末端为 a244e48，保留第四章第 11、12 节旧稿。现有公开合订本和接续说明保持原样。

本轮从第一卷文件页 103 的第 3 节及第四章第四分册文件页 333 的记号索引分别对照。新记录限于页码、校验与原创工程信息。

## 复核

在仓库根目录运行 `python review/ledger.py` 校验清单与页表。增补直接对照的证据时，在 [events.json](events.json) 中每页写一条记录，字段同表头，文件页使用整数。运行 `python review/ledger.py --write` 重建后再校验。保留历史提交。单独的表格检查不判断翻译正确性。

在仓库根目录运行 `python review/check_sources.py`，逐件比较清单规定的字节数、SHA-256 和 Git 对象号，并检查文件名与页序号在逐页表中恰好出现一次。分开存放的原件可传入所在目录，例如 `python review/check_sources.py originals`。此工具只读文件，不联网，不解析或执行 PostScript。摘要匹配表示文件与清单相符，无法据此判断原始手稿是否缺文。
