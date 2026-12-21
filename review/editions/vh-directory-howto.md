# 超平面截面与锥投影　重建拟目与馆稿对照

将 `vh_directory.py`、`vh-directory.csv` 和[异本逐页索引](vh-index-howto.md)所用的文件放在同一目录。下面以第五卷为例，换用合订本时请同时换掉两条命令中的源码和 PDF 路径。需要 Python 3.10 或更高版本、Poppler 的 `pdfinfo`。第二条命令中的 `--audit-links` 另需 Python 包 `pypdfium2`。

```text
python review/editions/vh_index.py --tex build/EGA-V.tex --pdf build/EGA-V.pdf --out build --strict
python review/editions/vh_directory.py --tex build/EGA-V.tex --pdf build/EGA-V.pdf --index build/vh-index.csv --out build --audit-links
```

第一步从台账、源码和所编译的 PDF 生成 388 项异本索引。第二步读取同一版本和这份索引。拟目、正文目题、说明中有关第 16 目的句子都须与[对照表](vh-directory.csv)吻合。程序再查 388 项页标、译文开头短语、章内行列、PDF 页码与坐标、171 条馆藏网址及目录所引原件的页次。

第二步的两个输出可以和译本放在同一目录，随译本迁移。

- `vh-directory-links.md` 前半列拟目所指的十五个目题和作者谈第十六目的原话。后半按档号和文件页次列全本篇用到的两份藏稿，每对数字都分别指向原件和所用译本的实际文件页。只对照网址和页次，未逐条联网测试。阅读器不处理 PDF 的页片段时，可按数字翻页。
- `vh-directory-jumps.csv` 在原表的十栏之外，记录拟目页、各项目标的文件页与坐标、实测状态和译本 PDF 的 SHA-256。逐页坐标另见第一步的 `vh-index.csv`。全部页次从 1 起算，馆藏档案的第一页是馆方题页。

加上 `--audit-links` 后，程序读取 PDF 拟目页的链接矩形、矩形内文字、链接目标及各目标附近的题字。正文标题须在目标的下方、读者可见的范围内。省略该选项时仍检查命名目标，实测状态写作“未测”。程序适用于含全篇的合订本、第五卷或整篇校样。独立的单批校样仅含选段，不能据以重建全索引。

两种排印英本的第 7 目题自第 18 页末接到第 19 页首，表中以空格隔开这两个页数。馆藏第 24 号的第 2 目题在第 10 页顶，页标放在题后。该本的第 12 至 15 目正文缺，表中留空。第 16 项各栏均指向说明这一目的句子。修改范围、名称或译文排法后，应对照原件再更新表和程序。
