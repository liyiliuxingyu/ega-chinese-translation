# 从主分支恢复的译校稿

[逐次校记索引](INDEX.md) · [数学疑点、补证与作者勘误](QUESTIONS.md) · [逐页进度](../pages.csv)

## 第五章馆藏引文

[IHÉS 馆藏目录](ihes.csv)分列 36 件、318 个文件面，含整件的大小和 SHA-256。档号与文件夹不总是一一对应。引文链接的页码从 PDF 第一面数起，与打字页号、手写页号分列。馆稿中包含另稿、旁证和重扫，不能把 318 面加到全书底本的计数中。馆藏出处为 Les archives de l’IHES（omeka.ihes.fr），2026 年 12 月 22 日提取。见[馆方使用说明](https://archives.ihes.fr/mentions-legales)。

运行 `python review/editions/catalogue.py` 会逐条检查校记中的馆藏地址和页码范围。另可运行 `python review/editions/check_ihes.py --online` 核对远端文件头和服务器所报长度。后者只取开头几个字节，不能验证文件全文的摘要。

## 续作与发布

每阶段独立保存源码差异、校记、逐页表和校样。正式校样、合订本或分卷文件编译后，立即检查缺字、越界、链接、隐私和 SHA-256，随即用普通 Git 提交同步至本项目 GitHub 主分支并核实远端提交。可公开的新增文件不积压到下一个阶段。遇到失败时保留本地检查点并记录未同步项，修复后重试，禁止强推。原始扫描、临时编译目录、个人文件、密钥及未经授权的材料不进入新提交。


按首次接续时的主线 [8637af2](https://github.com/liyiliuxingyu/ega-chinese-translation/commit/8637af2f71627db77588113e35f418c324b66855) 建立独立系列 R。第 97 版合订源码是可重建底稿。A01–A11 保存了逐页核查范围，未随附相应单行本的源码。R 系列保留这些记录，只计实际新核的范围。后续已[恢复第 98、99 版](RECOVERY.md)，R20、R21 和 R23 分段合校。

从 5 个远端分支、13 个标签、两个拉取请求引用检查了 119 个可达提交的变更路径。未并入主线的 a244e48 保存第四章第 11 和 12 节的旧稿。13 个公开发行版截至 v28。88 个历史 ZIP 共 4,137 个成员，通过 CRC 检查，目录未见第 98、99 版。未递归解包嵌套压缩文件。第 97 版校验表 24 项相符。13 件底本共 230,989,742 字节，均与原件清单相符。

## 重建方法

在仓库根目录用 Python 3.10 以上版本和 XeLaTeX 运行下列命令。默认按 ctexbook 排版，需安装中文字体、amsmath、mathtools、mathrsfs、tikz-cd、footmisc、bookmark、adjustbox 等包。完整 TeX Live 可提供这些依赖。脚本不改归档稿。正文以第 97 版 SHA-256 为准，遇到底稿变更会报错退出。

```sh
python review/editions/build.py r01
python review/editions/build.py r01 --book --tex-only
python review/ledger.py
python review/check_sources.py
```

首条生成单行本、可编辑源码与检查数据。第二条生成合订工作稿源码，去掉 `--tex-only` 可编译全稿。产物在 `build/r01`，可加 `--out` 改目录。默认三遍编译，检查缺字、越界、未定义引用和页数稳定性。脚本会报告排版警告，不能代替逐页对读。若 TeX 更新后旧格式与内核不匹配，可在空白临时目录执行 `xetex -ini -jobname=xelatex -progname=xelatex -halt-on-error "*xelatex.ini"`，把该目录置于当前会话的 TEXFORMATS 搜索路径最前并保留默认路径。

## R01 第一卷第 104 至 111 页

[逐页校记与补证](R01.md) · [校订程序](r01.py) · [全书逐页表](../pages.csv)

单行本从（2.5.3）至（3.3.15），第 111 页余文另计。合订稿从（3.2.8）后跳至卷末增补，单行本在该处排入增补。该增补不重复计数。三遍各 10 页，46 个内部链接目标有效。末遍无缺字、越界或未定义引用，有 1 次盒子松散和 3 条字体提示。人工检查图、正文与脚注后将一处落单的增补标题与其条文同排。

## R02 第一卷第 169 至 171 页

用 `python review/editions/build.py r02` 重建 9.1 单行本。`--book` 合并 R01、R02 两阶段的校订。每次从原稿重新构建，逐段验证修改前后摘要。[逐页校记与论证](R02.md)包括 9.1.13 删除有限型假设时的反例。

## R03 第二卷清单一第 217 至 221 页节选

运行 `python review/editions/build.py r03` 重建 1.8 与 3.2.9 的增补。[校记](R03.md)附三处独立论证。合订稿中 3.2.9 只存一份，第一章和清单一之间可相互跳转。

## R04 第四章记号索引

使用 `python review/editions/build.py r04` 重建单行本。合订稿保留跨节链接，单行本只保留印字。[校记](R04.md) · [原引与正文核对](iv4-references.csv)

## R05 第一卷第 171 至 173 页

运行 `python review/editions/build.py r05` 重建 [9.2–9.3](R05.md)。合订本编译时将与本机内核不兼容的 description 下一行标签样式改回标准样式。原第 97 版不改动。正常编译三遍，页数或标签变化时最多再排两遍。逐页结论仍以登记范围为限。

## R06 第一卷第 111 至 119 页

运行 `python review/editions/build.py r06` 重建 [3.4–3.7](R06.md) 及清单二相关条目。术语表从[本段](terms.csv)起陆续汇入，表内保留原书所用的时代术语。

## R07 第一卷第 9 节

运行 `python review/editions/build.py r07` 重建 9.1 至 9.6 的合排本。新增 [9.4 至 9.6 及清单二 B4 的校记](R07.md)。此前各节的逐页对照仍见 R02、R05。

## R08 第四章术语索引

运行 `python review/editions/build.py r08`。见[校记](R08.md)及[法中术语与正文条号](iv4-terms.csv)。

## R09 第一卷第 4 节

运行 `python review/editions/build.py r09` 重建[第 4 节及四处作者勘误](R09.md)。

## R10 形式概形与分卷重建

单排 [10.1 至 10.3](R10.md) 用 python review/editions/build.py r10。合订和分卷可在仓库根目录执行下面的命令，或在 Windows 双击 review/editions/rebuild.cmd。脚本默认取最新校次，复建旧校次时在 volumes.py 后加相应的小写编号。

    python review/editions/volumes.py --local-format
    python review/editions/verify.py dist/r10

第二行验证时将 r10 换成实际的校次目录。Python 3.10 以上、完整 TeX Live 2026（XeTeX、ctex、中文字体、amsmath、mathrsfs、TikZ、tikz-cd、enumitem、footmisc、bookmark、adjustbox 等）即可排印，独立复查 PDF 还需安装 pypdf。临时生成 XeLaTeX 格式，无须改动系统。已有输出目录将拒绝覆盖，可用 --out 指定新目录。--only I III 只生成第一、三卷，--tex-only 只生成可编辑源码。默认并行两份，--jobs 可调整。--keep-logs 保留中间记录。三至五遍后核日志、页数稳定性和转换警告，输出 audit.json 与 SHA256SUMS。PDF 生成时间可变，校验清单对应本次构建。

以内容标记划分第 0 章，§§1–7 归第一卷，§§8–13 归第三卷，§§14–23 归第四卷。各卷书末材料按所载分册安排，译稿来源和历史说明仍在合订本。跨卷链接保留印字。第五卷残稿只包括原工程已录部分。未新增或推定任何缺页。可用 verify.py 复核页数、散列、内部链接和 IV 两表条号的目标出现次数，不能据此推断中文内容或目标语义均已核实。

R10 末遍合订与五份分排本都未见缺字、越界、未解析引用或重号警告。合订本内部链接 4866 个，分排本依次为 2075、190、217、1576、734 个，未见悬空目标。合订本有 76 条行页疏松、4 条花体字号提示。分卷亦有此类提示，详见审计文件。

## R11 第四章第四分册原目录

单排用 `python review/editions/build.py r11`。[校记](R11.md)及[81 处定位](iv4-contents.csv)区分原列页码与实际题头。

## R12 第一卷第 5 节

单排用 `python review/editions/build.py r12`。[对照记录和数学复核](R12.md)。

## R13 第一卷 10.4 至 10.5

单排用 `python review/editions/build.py r13`。[对照记录和数学复核](R13.md)。

## R14 第一卷 1.1 至 1.3

单排用 `python review/editions/build.py r14`。[对照记录和数学复核](R14.md)。

## R15 第一卷 1.4 至 1.5

单排用 `python review/editions/build.py r15`。[对照记录和数学复核](R15.md)。

## R16 第一卷 10.6

单排用 `python review/editions/build.py r16`。[对照记录和数学复核](R16.md)。

## R17 第一卷第 6 节

单排用 `python review/editions/build.py r17`。[对照记录和数学复核](R17.md)。

## R18 第一卷第 1 节合排

单排用 `python review/editions/build.py r18`。[对照记录和数学复核](R18.md)。

## R19 第一卷 10.7 至 10.8

单排用 `python review/editions/build.py r19`。[对照记录和数学复核](R19.md)。

## R20 第一卷第 2 节与第 99 版异文

单排用 `python review/editions/build.py r20`。[对照记录和数学复核](R20.md)。

## R21 第 98 版第一卷第 1 节和 1.8 合校

单排用 `python review/editions/build.py r21`。[对照记录和数学复核](R21.md)。

## R22 第一卷 10.9 和 10.10

单排用 `python review/editions/build.py r22`。[对照记录和数学复核](R22.md)。

## R23 第 98、99 版与主线合校

[校记和复核范围](R23.md) · [重建与合并](r23.py) · [对应单行校样](../pdf/r23.pdf)

在仓库根目录执行 `python review/editions/build.py r23` 可单排第二章例（2.4.3）、第四章 21.11 至 21.15 及续书目。执行 `python review/editions/volumes.py r23 --local-format` 重排合订本、分卷和残稿。各阶段校样及 SHA-256 在 [pdf 目录](../pdf/)。

## R24 第一卷第 7 节有理映射

单排用 `python review/editions/build.py r24`。[对照记录和数学复核](R24.md)。

## R25 第一卷 10.11 和 10.12

单排用 `python review/editions/build.py r25`。[对照记录和数学复核](R25.md)。

## R26 第一卷第 8 节和 Chevalley 概形

单排用 `python review/editions/build.py r26`。[对照记录和数学复核](R26.md)。

## R27 第一卷记号、术语、原目录及印记

单排用 `python review/editions/build.py r27`。[对照记录和数学复核](R27.md)。

## R28 第一卷 10.13 和 10.14

单排用 `python review/editions/build.py r28`。[对照记录和数学复核](R28.md)。

## R29 第四章第四分册清单三 A 第 345 至 347 页

单排用 `python review/editions/build.py r29`。[对照记录和数学复核](R29.md)。

## R30 第一卷卷首和导言

单排用 `python review/editions/build.py r30`。[对照记录和数学复核](R30.md)。

## R31 第一卷 10.15 和书目

单排用 `python review/editions/build.py r31`。[对照记录和数学复核](R31.md)。

## R32 第四章清单三 B 第 1 至 8 项和初印撤销条文

单排用 `python review/editions/build.py r32`。[对照记录和数学复核](R32.md)。

## R33 第四章清单三 B 第 9 至 16 项与外微分

单排用 `python review/editions/build.py r33`。[对照记录和数学复核](R33.md)。

## R34 第四章清单三 B 第 17 至 23 项

单排用 `python review/editions/build.py r34`。[对照记录和数学复核](R34.md)。

## R35 第四章清单三 B 第 24 至 29 项

单排用 `python review/editions/build.py r35`。[对照记录和数学复核](R35.md)。

## R36 第一卷目录、术语及编号校核

单排用 `python review/editions/build.py r36`。[对照记录和数学复核](R36.md)。

在仓库根目录运行 `python review/editions/verify_i.py --stage r36` 可复查第一卷编号、术语和目录。正文第 1 节与第 2 节在原印 97 页相接，第 2 节与第 3 节在原印 104 页相接，这两页分别根据 R18 与 R20、R20 与 R01 的合并记录更新。总表按原件与文件页唯一计数。

## R37 第四章清单三 B 第 30 至 36 项

单排用 `python review/editions/build.py r37`。[对照记录和数学复核](R37.md)。

## R38 第 0 章 1.0 至 1.3

单排用 `python review/editions/build.py r38`。[对照记录和数学复核](R38.md)。

## R39 第四章清单三 B 第 37 至 43 项及谢瓦莱判据

单排用 `python review/editions/build.py r39`。[对照记录和数学复核](R39.md)。

## R40 第 0 章 1.4 至 1.7

单排用 `python review/editions/build.py r40`。[对照记录和数学复核](R40.md)。

## R41 第四章清单三 B 第 44 至 52 项

单排用 `python review/editions/build.py r41`。[对照记录和数学复核](R41.md)。

## R42 第 0 章第 2 节及清单一（2.1.6）

单排用 `python review/editions/build.py r42`。[对照记录和数学复核](R42.md)。

## R43 清单三 B 第 53 项及除子的逆像

单排用 `python review/editions/build.py r43`。[对照记录和数学复核](R43.md)。

## R44 第 0 章 3.1 至 3.4 的预层和层

单排用 `python review/editions/build.py r44`。[对照记录和数学复核](R44.md)。

## R45 第 0 章 3.5 至 3.8

单排用 `python review/editions/build.py r45`。[对照记录和数学复核](R45.md)。

## R46 第二卷前置页及 1.1 至 1.3

单排用 `python review/editions/build.py r46`。[对照记录和数学复核](R46.md)。

## R47 第 0 章第 4 节

单排用 `python review/editions/build.py r47`。[对照记录和数学复核](R47.md)。

## R48 第 0 章 5.1 至 5.3

单排用 `python review/editions/build.py r48`。[对照记录和数学复核](R48.md)。

## R49 第二卷 1.4 至 1.6

单排用 `python review/editions/build.py r49`。[对照记录和数学复核](R49.md)。

## R50 第四章 21.1 至 21.3.5

单排用 `python review/editions/build.py r50`。[对照记录和数学复核](R50.md)。

## R51 第 0 章 5.4 至 5.5

单排用 `python review/editions/build.py r51`。[对照记录和数学复核](R51.md)。

## R52 第 0 章第 6 节平坦性

单排用 `python review/editions/build.py r52`。[对照记录和数学复核](R52.md)。

## R53 第二卷 1.7 的对称代数与向量丛

单排用 `python review/editions/build.py r53`。[对照记录和数学复核](R53.md)。

## R54 第四章 21.5 的直像与范数

单排用 `python review/editions/build.py r54`。[对照记录和数学复核](R54.md)。

## R55 第三卷第一分册 4.2 与直像茎的完备化

单排用 `python review/editions/build.py r55`。[对照记录和数学复核](R55.md)。

## R56 第 0 章 7.1 至 7.2 的进制环

单排用 `python review/editions/build.py r56`。[对照记录和数学复核](R56.md)。

## R57 第二卷第 2 节开篇及 2.1 的分次环与分次模

单排用 `python review/editions/build.py r57`。[对照记录和数学复核](R57.md)。

## R58 第四章 21.6 与除子相伴的余维一循环

单排用 `python review/editions/build.py r58`。[对照记录和数学复核](R58.md)。

## R59 第三卷第一分册第 4 节开篇和 4.1

单排用 `python review/editions/build.py r59`。[对照记录和数学复核](R59.md)。

## R60 第 0 章 7.3 至 7.5 的完备化和分次提升

单排用 `python review/editions/build.py r60`。[对照记录和数学复核](R60.md)。

## R61 第二卷 2.2 的齐次分式

单排用 `python review/editions/build.py r61`。[对照记录和数学复核](R61.md)。

## R62 第二卷 2.3 的齐次素谱

单排用 `python review/editions/build.py r62`。[对照记录和数学复核](R62.md)。

## R63 第四章 21.7 的正循环与闭子预概形

单排用 `python review/editions/build.py r63`。[对照记录和数学复核](R63.md)。

## R64 第三卷第一分册 4.3 的 Zariski 连通性定理

单排用 `python review/editions/build.py r64`。[对照记录和数学复核](R64.md)。

## R65 第一卷第 0 章 7.6 至 7.8

单排用 `python review/editions/build.py r65`。[对照记录和数学复核](R65.md)。

## R66 第二卷 2.4 的射影谱构造

单排用 `python review/editions/build.py r66`。[对照记录和数学复核](R66.md)。

## R67 第四章 21.8 除子与正规化

单排用 `python review/editions/build.py r67`。[对照记录和数学复核](R67.md)。

## R68 第三卷第一分册 4.4 的 Zariski 主定理

单排用 `python review/editions/build.py r68`。[对照记录和数学复核](R68.md)。

## R69 第一卷理想及理想层的字形

单排用 `python review/editions/build.py r69`。[对照记录和数学复核](R69.md)。

## R70 第二卷 2.5 分次模的相伴层

单排用 `python review/editions/build.py r70`。[对照记录和数学复核](R70.md)。

## R71 第四章 21.9 一维预概形上的除子

单排用 `python review/editions/build.py r71`。[对照记录和数学复核](R71.md)。

## R72 第三卷第一分册 4.5 的同态模完备化

单排用 `python review/editions/build.py r72`。[对照记录和数学复核](R72.md)。

## R73 第二卷 2.6 分次模的截面

单排用 `python review/editions/build.py r73`。[对照记录和数学复核](R73.md)。

## R74 第一卷扉页与第一章提要

单排用 `python review/editions/build.py r74`。[对照记录和数学复核](R74.md)。

## R75 第四章 21.10 的循环逆像与有理系数

单排用 `python review/editions/build.py r75`。[对照记录和数学复核](R75.md)。

## R76 第二卷 2.7 有限性条件

单排用 `python review/editions/build.py r76`。[对照记录和数学复核](R76.md)。

## R77 第三卷第一分册书首、第 0 章第 8 节及目录

单排用 `python review/editions/build.py r77`。[对照记录和数学复核](R77.md)。

## R78 第四章 21.10 的有理系数、直像与平坦换基

单排用 `python review/editions/build.py r78`。[对照记录和数学复核](R78.md)。

## R79 第三卷第一分册 4.6 形式态射与通常态射之间的关系

单排用 `python review/editions/build.py r79`。[对照记录和数学复核](R79.md)。

## R80 第二卷 2.8 的函子性

单排用 `python review/editions/build.py r80`。[对照记录和数学复核](R80.md)。

## R81 第四章 21.10 末的范数、长度与投影公式

单排用 `python review/editions/build.py r81`。[对照记录和数学复核](R81.md)。

## R82 第三卷预备知识第 9 节的可构造集和函数

单排用 `python review/editions/build.py r82`。[对照记录和数学复核](R82.md)。

## R83 第三卷 4.7 与 4.8 的丰沛性判据及形式预概形的有限态射

单排用 `python review/editions/build.py r83`。[对照记录和数学复核](R83.md)。

## R84 第二卷 2.9 齐次素谱的闭子概形

单排用 `python review/editions/build.py r84`。[对照记录和数学复核](R84.md)。

## R85 第四章 21.11 正则局部环的析因性

单排用 `python review/editions/build.py r85`。[对照记录和数学复核](R85.md)。

## R86 第三卷预备知识第 10 节平坦性

单排用 `python review/editions/build.py r86`。[对照记录和数学复核](R86.md)。

## R87 第三卷 5.1 和 5.2 的形式完备化与代数化

单排用 `python review/editions/build.py r87`。[对照记录和数学复核](R87.md)。

## R88 第二卷 3.1 拟凝聚分次代数的齐次谱

单排用 `python review/editions/build.py r88`。[对照记录和数学复核](R88.md)。

## R89 第四章 21.12.1 至 21.12.10 仿射包络与仿射性缺陷

单排用 `python review/editions/build.py r89`。[对照记录和数学复核](R89.md)。

## R90 第三卷预备知识 11.1 和 11.2 谱序列与滤过复形

单排用 `python review/editions/build.py r90`。[对照记录和数学复核](R90.md)。

## R91 第三卷 5.3 至 5.5 代数化定理、应用与形式预概形

单排用 `python review/editions/build.py r91`。[对照记录和数学复核](R91.md)。

## R92 第二卷 3.2 齐次谱上的分次模与扭转

单排用 `python review/editions/build.py r92`。[对照记录和数学复核](R92.md)。

## R93 第四章 21.12.11 至 21.12.17 范德瓦尔登纯性定理与纤维同构

单排用 `python review/editions/build.py r93`。[对照记录和数学复核](R93.md)。

## R94 第三卷预备知识 11.3 和 11.4 双复形与导出函子

单排用 `python review/editions/build.py r94`。[对照记录和数学复核](R94.md)。

## R95 第三卷第一分册书目、记号索引、术语索引和目录

单排用 `python review/editions/build.py r95`。[对照记录和数学复核](R95.md)。

## R96 第二卷 3.3 扭转直像和截面模

单排用 `python review/editions/build.py r96`。[对照记录和数学复核](R96.md)。

## R97 第四章 21.13.1 至 21.13.8 旁析因偶与旁析因局部环

单排用 `python review/editions/build.py r97`。[对照记录和数学复核](R97.md)。

## R98 第三卷预备知识 11.5 和 11.6 超上同调中的归纳极限与超同调

单排用 `python review/editions/build.py r98`。[对照记录和数学复核](R98.md)。

## R99 第三卷第一分册第三章章题和 1.1 至 1.3

单排用 `python review/editions/build.py r99`。[对照记录和数学复核](R99.md)。

## R100 第二卷 3.4 有限型、统一消失界与截面生成

单排用 `python review/editions/build.py r100`。[对照记录和数学复核](R100.md)。

## R101 第四章 21.13.9 旁析因局部环的六组例

单排用 `python review/editions/build.py r101`。[对照记录和数学复核](R101.md)。

## R102 第三卷预备知识 11.7 和 11.8 双复形的超同调及单形上同调

单排用 `python review/editions/build.py r102`。[对照记录和数学复核](R102.md)。

## R103 第三卷 1.4 任意预概形的上同调及第六节校记

单排用 `python review/editions/build.py r103`。[对照记录和数学复核](R103.md)。

## R104 第二卷 3.5 齐次谱的函子性

单排用 `python review/editions/build.py r104`。[对照记录和数学复核](R104.md)。

## R105 第四章 21.13.10 至 21.13.16 旁析因性、扭子与余维一循环

单排用 `python review/editions/build.py r105`。[对照记录和数学复核](R105.md)。

## R106 第三卷预备知识 11.9 至 12.1.3 有限型复形、示性数与层上同调

单排用 `python review/editions/build.py r106`。[对照记录和数学复核](R106.md)。

## R107 第三卷 2.1 射影空间上的上同调与对偶性

单排用 `python review/editions/build.py r107`。[对照记录和数学复核](R107.md)。

## R108 第二卷 3.6 至 3.7 闭浸入与相伴态射

单排用 `python review/editions/build.py r108`。[对照记录和数学复核](R108.md)。

## R109 第四章 21.14.1 和 21.14.2 的原证与不可分剩余域

单排用 `python review/editions/build.py r109`。[对照记录和数学复核](R109.md)。

## R110 第三卷预备知识 12.1.4 至 12.1.7 杯积及其函子性

单排用 `python review/editions/build.py r110`。[对照记录和数学复核](R110.md)。

## R111 第三卷 2.2 至 2.3.1 相对消失及清单二 B 第 26、27 项

单排用 `python review/editions/build.py r111`。[对照记录和数学复核](R111.md)。

## R112 第二卷 3.8 的开浸入与次数条件

单排用 `python review/editions/build.py r112`。[对照记录和数学复核](R112.md)。

## R113 第四章 21.14.3 光滑态射与闭集的可构造性

单排用 `python review/editions/build.py r113`。[对照记录和数学复核](R113.md)。

## R114 第三卷预备知识 12.2 和 12.3 杯积、扩张及其直像

单排用 `python review/editions/build.py r114`。[对照记录和数学复核](R114.md)。

## R115 第三卷 2.3.2 至 2.3.8 及四处互引

单排用 `python review/editions/build.py r115`。[对照记录和数学复核](R115.md)。

## R116 第二卷 `4 及 4.1 射影丛

单排用 `python review/editions/build.py r116`。[对照记录和数学复核](R116.md)。

## R117 第四章 21.14.4 四则附注和续书目

单排用 `python review/editions/build.py r117`。[对照记录和数学复核](R117.md)。

## R118 第三卷预备知识 12.4 超上同调与复合直像

单排用 `python review/editions/build.py r118`。[对照记录和数学复核](R118.md)。

## R119 第三卷 2.4 与 2.5 基本定理的推广及欧拉示性数

单排用 `python review/editions/build.py r119`。[对照记录和数学复核](R119.md)。

## R120 第二卷 4.2.1 至 4.2.6 射影丛的态射

单排用 `python review/editions/build.py r120`。[对照记录和数学复核](R120.md)。

## R121 第四章 21.15 相对除子

单排用 `python review/editions/build.py r121`。[对照记录和数学复核](R121.md)。

## R122 第三卷预备知识 13.1 和 13.2 射影系与稳定性

单排用 `python review/editions/build.py r122`。[对照记录和数学复核](R122.md)。

## R123 第三卷 2.6 丰沛性判据及第二卷有限态射的占优性

单排用 `python review/editions/build.py r123`。[对照记录和数学复核](R123.md)。

## R124 第二卷 4.2.7 至 4.2.10 及清单二 A

单排用 `python review/editions/build.py r124`。[对照记录和数学复核](R124.md)。

## R125 第四章第四分册记号及术语索引逐页对核

单排用 `python review/editions/build.py r125`。[对照记录和数学复核](R125.md)。

## R126 第三卷预备知识 13.3 和 13.4 射影极限及滤过

单排用 `python review/editions/build.py r126`。[对照记录和数学复核](R126.md)。

## R127 第三卷 3.1 分解引理及 3.2 有限性定理

单排用 `python review/editions/build.py r127`。[对照记录和数学复核](R127.md)。

## R128 第二卷 4.3 Segre 态射

单排用 `python review/editions/build.py r128`。[对照记录和数学复核](R128.md)。

## R129 第四章第 20 节导言及 20.1.1 至 20.1.10

单排用 `python review/editions/build.py r129`。[对照记录和数学复核](R129.md)。

## R130 第三卷预备知识 13.5 滤过复形谱序列的射影极限

单排用 `python review/editions/build.py r130`。[对照记录和数学复核](R130.md)。

## R131 第三卷 3.3 及 3.4 有限性定理与形式概形

单排用 `python review/editions/build.py r131`。[对照记录和数学复核](R131.md)。

## R132 第二卷 4.4.1 至 4.4.7 甚丰沛层

单排用 `python review/editions/build.py r132`。[对照记录和数学复核](R132.md)。

## R133 第四章 20.1.11 至 20.1.13 逆像与解析化

单排用 `python review/editions/build.py r133`。[对照记录和数学复核](R133.md)。

## R134 第三卷预备知识 13.6 滤过同伦与谱序列

单排用 `python review/editions/build.py r134`。[对照记录和数学复核](R134.md)。

## R135 第四章第一分册卷首、提要及预备知识 14.1

单排用 `python review/editions/build.py r135`。[对照记录和数学复核](R135.md)。

## R136 第二卷 4.4.8 至 4.4.11 甚丰沛性的运算

单排用 `python review/editions/build.py r136`。[对照记录和数学复核](R136.md)。

## R137 第四章 20.2.1 至 20.2.10 伪态射与伪函数

单排用 `python review/editions/build.py r137`。[对照记录和数学复核](R137.md)。

## R138 第三卷预备知识 13.7.1 至 13.7.6

单排用 `python review/editions/build.py r138`。[对照记录和数学复核](R138.md)。

## R139 第四章预备知识 14.2 至 14.3 余维数与饱和链

单排用 `python review/editions/build.py r139`。[对照记录和数学复核](R139.md)。

## R140 第二卷 4.5.1 至 4.5.5 丰沛性

单排用 `python review/editions/build.py r140`。[对照记录和数学复核](R140.md)。

## R141 第四章 20.2.11 至 20.2.16 分母理想与非分离例

单排用 `python review/editions/build.py r141`。[对照记录和数学复核](R141.md)。

## R142 第三卷预备知识 13.7.7 至 13.7.8 与清单二 B 第 24 项

单排用 `python review/editions/build.py r142`。[对照记录和数学复核](R142.md)。

## R143 第四章预备知识 15.1.1 至 15.1.12 正则序列

单排用 `python review/editions/build.py r143`。[对照记录和数学复核](R143.md)。

## R144 第二卷 4.5.6 至 4.5.12 及四次曲线反例

单排用 `python review/editions/build.py r144`。[对照记录和数学复核](R144.md)。

## R145 第四章 20.3.1 至 20.3.7 复合伪态射与局部谱

单排用 `python review/editions/build.py r145`。[对照记录和数学复核](R145.md)。

## R146 第三卷第二分册卷首、6.1 和目录

单排用 `python review/editions/build.py r146`。[对照记录和数学复核](R146.md)。

## R147 第四章预备知识 15.1.13 至 15.1.21 的正则序列

单排用 `python review/editions/build.py r147`。[对照记录和数学复核](R147.md)。

## R148 第二卷 4.5.13 与 4.5.14 幂次与粘合

单排用 `python review/editions/build.py r148`。[对照记录和数学复核](R148.md)。

## R149 第四章 20.3.8 至 20.3.8.6 射影极限中的伪态射

单排用 `python review/editions/build.py r149`。[对照记录和数学复核](R149.md)。

## R150 第三卷 6.2 预概形上的超上同调与 P02 补证

单排用 `python review/editions/build.py r150`。[对照记录和数学复核](R150.md)。

## R151 第四章预备知识 15.2 环化空间上的正则序列

单排用 `python review/editions/build.py r151`。[对照记录和数学复核](R151.md)。

## R152 第二卷 4.6.1 至 4.6.7 与分离性判据

单排用 `python review/editions/build.py r152`。[对照记录和数学复核](R152.md)。

## R153 第四章 20.3.8.7 至 20.3.10 重合预概形与忠实平坦下降

单排用 `python review/editions/build.py r153`。[对照记录和数学复核](R153.md)。

## R154 第三卷 6.3 两个模复形的超 Tor

单排用 `python review/editions/build.py r154`。[对照记录和数学复核](R154.md)。

## R155 第四章预备知识 16.1 环的维数

单排用 `python review/editions/build.py r155`。[对照记录和数学复核](R155.md)。

## R156 第二卷 4.6.8 至 4.6.12 延拓与次数界

单排用 `python review/editions/build.py r156`。[对照记录和数学复核](R156.md)。

## R157 第四章 20.3.11 至 20.3.13 平坦换底后的定义域

单排用 `python review/editions/build.py r157`。[对照记录和数学复核](R157.md)。

## R158 第三卷 6.4 复形的超 Tor 层

单排用 `python review/editions/build.py r158`。[对照记录和数学复核](R158.md)。

## R159 第四章预备知识 16.2 诺特半局部环的维数

单排用 `python review/editions/build.py r159`。[对照记录和数学复核](R159.md)。

## R160 第二卷 4.6.13 与清单二 B 第 18 项

单排用 `python review/editions/build.py r160`。[对照记录和数学复核](R160.md)。

## R161 第四章 20.4.1 至 20.4.5 图、投影和普遍开换底

单排用 `python review/editions/build.py r161`。[对照记录和数学复核](R161.md)。

## R162 第三卷 6.5 拟凝聚模复形的局部超 Tor 函子（一般情形）

单排用 `python review/editions/build.py r162`。[对照记录和数学复核](R162.md)。

## R163 第四章预备知识 16.3 诺特局部环中的参数系

单排用 `python review/editions/build.py r163`。[对照记录和数学复核](R163.md)。

## R164 第二卷 4.6.14 至 4.6.18 丰沛性

单排用 `python review/editions/build.py r164`。[对照记录和数学复核](R164.md)。

## R165 第四章 20.4.6 至 20.4.10 有理映射的赋值判据

单排用 `python review/editions/build.py r165`。[对照记录和数学复核](R165.md)。

## R166 第三卷 6.6 整体超 Tor 与 Künneth 谱序列（仿射底）

单排用 `python review/editions/build.py r166`。[对照记录和数学复核](R166.md)。

## R167 第四章预备知识 16.4 深度与余深度

单排用 `python review/editions/build.py r167`。[对照记录和数学复核](R167.md)。

## R168 第二卷第 5 节与 5.1.1 至 5.1.6

单排用 `python review/editions/build.py r168`。[对照记录和数学复核](R168.md)。

## R169 第四章 20.4.11 至 20.5.4 延拓、余维与相对伪态射

单排用 `python review/editions/build.py r169`。[对照记录和数学复核](R169.md)。

## R170 第三卷 6.7.1 至 6.7.6 一般底上的整体超 Tor 及 Künneth 谱序列

单排用 `python review/editions/build.py r170`。[对照记录和数学复核](R170.md)。

## R171 第四章预备知识 16.5 Cohen–Macaulay 模

单排用 `python review/editions/build.py r171`。[对照记录和数学复核](R171.md)。

## R172 第二卷 5.1.7 至 5.1.12 与第四章的推广

单排用 `python review/editions/build.py r172`。[对照记录和数学复核](R172.md)。

## R173 第四章 20.5.5 至 20.5.8 相对伪态射的复合与换底

单排用 `python review/editions/build.py r173`。[对照记录和数学复核](R173.md)。

## R174 第三卷 6.7.7 至 6.7.13 Künneth 公式和整体超 Tor 的函子性

单排用 `python review/editions/build.py r174`。[对照记录和数学复核](R174.md)。

## R175 第四章预备知识 17.1 正则局部环与正则参数系

单排用 `python review/editions/build.py r175`。[对照记录和数学复核](R175.md)。

## R176 第二卷 5.2.1 及清单二 A 两处更正

单排用 `python review/editions/build.py r176`。[对照记录和数学复核](R176.md)。

## R177 第四章 20.6.1 至 20.6.4 相对亚纯函数与截面

单排用 `python review/editions/build.py r177`。[对照记录和数学复核](R177.md)。

## R178 第三卷 6.8 至 6.9.4 部分超 Tor 和两组谱序列

单排用 `python review/editions/build.py r178`。[对照记录和数学复核](R178.md)。

## R179 第四章预备知识 17.2 射影维数与内射维数

单排用 `python review/editions/build.py r179`。[对照记录和数学复核](R179.md)。

## R180 第二卷 5.2.2 至 5.2.4 与清单二 B 第 19 条

单排用 `python review/editions/build.py r180`。[对照记录和数学复核](R180.md)。

## R181 第四章 20.6.5 至 20.6.9 相对正则性与逆像

单排用 `python review/editions/build.py r181`。[对照记录和数学复核](R181.md)。

## R182 第三卷 6.9.5 至 6.9.10 基变换谱序列的推论和取纤维

单排用 `python review/editions/build.py r182`。[对照记录和数学复核](R182.md)。

## R183 第四章预备知识 17.3 正则局部环的同调判据

单排用 `python review/editions/build.py r183`。[对照记录和数学复核](R183.md)。

## R184 第二卷 5.3 拟射影态射及清单二 A 订正

单排用 `python review/editions/build.py r184`。[对照记录和数学复核](R184.md)。

## R185 第四章第四分册卷首及 16.1 浸入的法向不变量

单排用 `python review/editions/build.py r185`。[对照记录和数学复核](R185.md)。

## R186 第三卷 6.10 某些上同调函子的局部结构及实现问题

单排用 `python review/editions/build.py r186`。[对照记录和数学复核](R186.md)。

## R187 第四章预备知识 18.1 增广环的逆像

单排用 `python review/editions/build.py r187`。[对照记录和数学复核](R187.md)。

## R188 第二卷 5.4.1 至 5.4.5 固有态射

单排用 `python review/editions/build.py r188`。[对照记录和数学复核](R188.md)。

## R189 第四章 16.2 浸入的法向不变量的函子性

单排用 `python review/editions/build.py r189`。[对照记录和数学复核](R189.md)。

## R190 第三卷 7.1 及 7.2 模的函子与张量积函子

单排用 `python review/editions/build.py r190`。[对照记录和数学复核](R190.md)。

## R191 第四章预备知识 18.2 平方零扩张、逆像和并和

单排用 `python review/editions/build.py r191`。[对照记录和数学复核](R191.md)。

## R192 第二卷 5.4.6 至 5.4.10 固有态射与有限族

单排用 `python review/editions/build.py r192`。[对照记录和数学复核](R192.md)。

## R193 第四章第四分册 16.3 预概形态射的基本微分不变量

单排用 `python review/editions/build.py r193`。[对照记录和数学复核](R193.md)。

## R194 第三卷 7.3 模的同调函子的正合性判据

单排用 `python review/editions/build.py r194`。[对照记录和数学复核](R194.md)。

## R195 第四章预备知识 18.3 扩张类的加法和中心作用

单排用 `python review/editions/build.py r195`。[对照记录和数学复核](R195.md)。

## R196 第二卷 5.5.1 至 5.5.4 射影态射

单排用 `python review/editions/build.py r196`。[对照记录和数学复核](R196.md)。

## R197 第四章第四分册 16.4.1 至 16.4.6 微分不变量的函子性

单排用 `python review/editions/build.py r197`。[对照记录和数学复核](R197.md)。

## R198 第三卷 7.4 张量复形同调函子的正合性判据与下界问题

单排用 `python review/editions/build.py r198`。[对照记录和数学复核](R198.md)。

## R199 第四章预备知识 18.4 代数扩张与余循环

单排用 `python review/editions/build.py r199`。[对照记录和数学复核](R199.md)。

## R200 第二卷 5.5.5 至 5.5.8 射影丛及其积

单排用 `python review/editions/build.py r200`。[对照记录和数学复核](R200.md)。

## R201 第四章第四分册 16.4.7 至 16.4.13 向量丛和截面的主部

单排用 `python review/editions/build.py r201`。[对照记录和数学复核](R201.md)。

## R202 第三卷 7.5 诺特局部环的情形

单排用 `python review/editions/build.py r202`。[对照记录和数学复核](R202.md)。

## R203 第四章预备知识 18.5 拓扑环的扩张与连续同态

单排用 `python review/editions/build.py r203`。[对照记录和数学复核](R203.md)。

## R204 第二章 5.6.1 周氏引理及不可约情形的归结

单排用 `python review/editions/build.py r204`。[对照记录和数学复核](R204.md)。

## R205 第四章第四分册 16.4.14 至 16.4.24 局部化、浸入与积

单排用 `python review/editions/build.py r205`。[对照记录和数学复核](R205.md)。

## R206 第三卷 7.6 正合性的下降、半连续性定理与 Grauert 判据

单排用 `python review/editions/build.py r206`。[对照记录和数学复核](R206.md)。

## R207 第四章预备知识第 19 节题及 19.0 形式光滑性引言

单排用 `python review/editions/build.py r207`。[对照记录和数学复核](R207.md)。

## R208 第二章 5.6.2 至 5.6.3 射影满射及固有性判据

单排用 `python review/editions/build.py r208`。[对照记录和数学复核](R208.md)。

## R209 第三卷 7.4.6 第二种假设下的可表性补证

单排用 `python review/editions/build.py r209`。[对照记录和数学复核](R209.md)。

## R210 第三卷 7.7.1 至 7.7.6 对固有态射的应用与可表性

单排用 `python review/editions/build.py r210`。[对照记录和数学复核](R210.md)。

## R211 第四章预备知识 19.1.1 至 19.1.8 形式态射与射影极限

单排用 `python review/editions/build.py r211`。[对照记录和数学复核](R211.md)。

## R212 第二章 6.1.1 至 6.1.4 整态射与有限态射

单排用 `python review/editions/build.py r212`。[对照记录和数学复核](R212.md)。

## R213 第四章第四分册 16.5.1 至 16.5.13 相对切层、切丛与导子

单排用 `python review/editions/build.py r213`。[对照记录和数学复核](R213.md)。

## R214 第三卷 7.7.7 至 7.7.12 函子的可表性与换底

单排用 `python review/editions/build.py r214`。[对照记录和数学复核](R214.md)。

## R215 第四章预备知识 19.1.9 至 19.1.15 左逆、局部判据及形式右逆

单排用 `python review/editions/build.py r215`。[对照记录和数学复核](R215.md)。

## R216 第二章 6.1.5 至 6.1.11 整态射及有限态射的性质

单排用 `python review/editions/build.py r216`。[对照记录和数学复核](R216.md)。

## R217 第四章第四分册 16.5.14 至 16.5.18 平方零提升与扭子

单排用 `python review/editions/build.py r217`。[对照记录和数学复核](R217.md)。

## R218 第三卷 7.8 上同调平坦性判据与光滑射影补例

单排用 `python review/editions/build.py r218`。[对照记录和数学复核](R218.md)。

## R219 第四章预备知识 19.2 至 19.3.4 形式投射与形式光滑

单排用 `python review/editions/build.py r219`。[对照记录和数学复核](R219.md)。

## R220 第二章 6.1.12 至 6.1.15 整态射的截面与有理映射

单排用 `python review/editions/build.py r220`。[对照记录和数学复核](R220.md)。

## R221 第四章第四分册 16.6 外幂与外微分

单排用 `python review/editions/build.py r221`。[对照记录和数学复核](R221.md)。

## R222 第三卷 7.9 欧拉–庞加莱特征数和希尔伯特多项式的不变性

单排用 `python review/editions/build.py r222`。[对照记录和数学复核](R222.md)。

## R223 第四章预备知识 19.3.5 至 19.3.9 形式光滑的稳定性与完备化

单排用 `python review/editions/build.py r223`。[对照记录和数学复核](R223.md)。

## R224 第二卷 6.2.1 至 6.2.4 拟有限态射

单排用 `python review/editions/build.py r224`。[对照记录和数学复核](R224.md)。

## R225 第四章第四分册 16.7 模的主部层与双模结构

单排用 `python review/editions/build.py r225`。[对照记录和数学复核](R225.md)。

## R226 第三卷第二分册记号、术语索引与目录

单排用 `python review/editions/build.py r226`。[对照记录和数学复核](R226.md)。

## R227 第四章预备知识 19.3.10 至 19.3.12 形式光滑的提升与作者撤销条目

单排用 `python review/editions/build.py r227`。[对照记录和数学复核](R227.md)。

## R228 第二卷 6.2.5 至 6.2.7 局部同构与拟有限态射

单排用 `python review/editions/build.py r228`。[对照记录和数学复核](R228.md)。

## R229 第四章第四分册 16.8.1 至 16.8.8 微分算子及连续性

单排用 `python review/editions/build.py r229`。[对照记录和数学复核](R229.md)。

## R230 第三卷第二分册清单二 A 第一卷勘误

单排用 `python review/editions/build.py r230`。[对照记录和数学复核](R230.md)。

## R231 第四章预备知识 19.4.1 至 19.4.5 形式光滑的判据

单排用 `python review/editions/build.py r231`。[对照记录和数学复核](R231.md)。

## R232 第二卷 6.3.1 至 6.3.5 整性及其局部判据

单排用 `python review/editions/build.py r232`。[对照记录和数学复核](R232.md)。

## R233 第四章第四分册 16.8.9 至 16.8.11 微分算子的复合与直和

单排用 `python review/editions/build.py r233`。[对照记录和数学复核](R233.md)。

## R234 第三卷第二分册清单二 A 余文及 B 前两项

单排用 `python review/editions/build.py r234`。[对照记录和数学复核](R234.md)。

## R235 第四章预备知识 19.4.6 至 19.4.7 基变与形式光滑

单排用 `python review/editions/build.py r235`。[对照记录和数学复核](R235.md)。

## R236 第二卷 6.3.6 至 6.3.10 整闭包及函数域扩张

单排用 `python review/editions/build.py r236`。[对照记录和数学复核](R236.md)。

## R237 第四章第四分册 16.9.1 至 16.9.9 正则浸入与拟正则浸入

单排用 `python review/editions/build.py r237`。[对照记录和数学复核](R237.md)。

## R238 第三卷第二分册清单二 B 第 3 至 13 项

单排用 `python review/editions/build.py r238`。[对照记录和数学复核](R238.md)。

## R239 第四章预备知识 19.5 至 19.5.4.1 对称代数与形式光滑

单排用 `python review/editions/build.py r239`。[对照记录和数学复核](R239.md)。

## R240 第二卷 6.4.1 至 6.4.3 初等对称函数与整性

单排用 `python review/editions/build.py r240`。[对照记录和数学复核](R240.md)。

## R241 第四章第四分册 16.9.10 至 16.9.13 正则浸入与余法层的正合列

单排用 `python review/editions/build.py r241`。[对照记录和数学复核](R241.md)。

## R242 第三卷第二分册清单二 B 第 14 至 21 项

单排用 `python review/editions/build.py r242`。[对照记录和数学复核](R242.md)。

## R243 第四章预备知识 19.5.4.2 至 19.5.5 有限滤过和增广完备化

单排用 `python review/editions/build.py r243`。[对照记录和数学复核](R243.md)。

## R244 第二章 6.4.4 至 6.4.7 行列式、特征多项式与整性

单排用 `python review/editions/build.py r244`。[对照记录和数学复核](R244.md)。

## R245 第四章第四分册 16.10 微分光滑态射

单排用 `python review/editions/build.py r245`。[对照记录和数学复核](R245.md)。

## R246 第三卷第二分册清单二 B 第 22 至 28 项

单排用 `python review/editions/build.py r246`。[对照记录和数学复核](R246.md)。

## R247 第四章预备知识 19.5.6 至 19.5.6.2 提升与投射性

单排用 `python review/editions/build.py r247`。[对照记录和数学复核](R247.md)。

## R248 第二章 6.4.8 至 6.4.10 行列式的层化和换底

单排用 `python review/editions/build.py r248`。[对照记录和数学复核](R248.md)。

## R249 第四章第四分册 16.11 微分光滑预概形上的微分算子

单排用 `python review/editions/build.py r249`。[对照记录和数学复核](R249.md)。

## R250 第三卷第二分册清单二 B 第 29 至 30 项及分册终核

单排用 `python review/editions/build.py r250`。[对照记录和数学复核](R250.md)。

## R251 第四章预备知识 19.5.6.3 及图 19.5.6.4

单排用 `python review/editions/build.py r251`。[对照记录和数学复核](R251.md)。

## R252 第二章 6.5.1 至 6.5.4 范数与换底及第四章 21.5.8 补记

单排用 `python review/editions/build.py r252`。[对照记录和数学复核](R252.md)。

## R253 第四章第四分册 16.12 特征零的情形

单排用 `python review/editions/build.py r253`。[对照记录和数学复核](R253.md)。

## R254 第四章第二分册档案附页及第 2 节至 2.1.5

单排用 `python review/editions/build.py r254`。[对照记录和数学复核](R254.md)。

## R255 第四章预备知识 19.5.6.5 至 19.5.6.6 保持滤过的提升

单排用 `python review/editions/build.py r255`。[对照记录和数学复核](R255.md)。

## R256 第二章 6.5.5 至 6.5.9 可逆层的范数与换底

单排用 `python review/editions/build.py r256`。[对照记录和数学复核](R256.md)。

## R257 第四章第四分册第 17 节导言和 17.1

单排用 `python review/editions/build.py r257`。[对照记录和数学复核](R257.md)。

## R258 第四章第二分册 2.1.6 至 2.1.14

单排用 `python review/editions/build.py r258`。[对照记录和数学复核](R258.md)。

## R259 第四章第一分册第零章 19.5.6.7

单排用 `python review/editions/build.py r259`。[对照记录和数学复核](R259.md)。

## R260 第二章 6.6.1 至 6.6.5 有限满态射与丰沛性

单排用 `python review/editions/build.py r260`。[对照记录和数学复核](R260.md)。

## R261 第四章第四分册 17.2 一般微分性质

单排用 `python review/editions/build.py r261`。[对照记录和数学复核](R261.md)。

## R262 第四章第二分册 2.2.1 至 2.2.6 忠实平坦模层

单排用 `python review/editions/build.py r262`。[对照记录和数学复核](R262.md)。

## R263 第四章第一分册第零章 19.5.6.8 至 19.5.8

单排用 `python review/editions/build.py r263`。[对照记录和数学复核](R263.md)。

## R264 第二章 6.6.6 至 6.6.10 有限代数和范数截面

单排用 `python review/editions/build.py r264`。[对照记录和数学复核](R264.md)。

## R265 第四章第四分册 17.3 光滑态射、非分歧态射、平展态射

单排用 `python review/editions/build.py r265`。[对照记录和数学复核](R265.md)。

## R266 第四章第二分册 2.2.7 至 2.2.13 忠实平坦的运算性质

单排用 `python review/editions/build.py r266`。[对照记录和数学复核](R266.md)。

## R267 第四章第一分册第零章 19.6.1 至 19.6.3

单排用 `python review/editions/build.py r267`。[对照记录和数学复核](R267.md)。

## R268 第二章 6.6.11 至 6.6.13 有限满态射和正规化

单排用 `python review/editions/build.py r268`。[对照记录和数学复核](R268.md)。

## R269 第四章第四分册 17.4.1 至 17.4.3 非分歧态射的刻画

单排用 `python review/editions/build.py r269`。[对照记录和数学复核](R269.md)。

## R270 第四章第二分册 2.2.14 至 2.2.17 忠实平坦的应用

单排用 `python review/editions/build.py r270`。[对照记录和数学复核](R270.md)。

## R271 第四章第一分册第零章 19.6.4 至 19.6.5.2

单排用 `python review/editions/build.py r271`。[对照记录和数学复核](R271.md)。

## R272 第二章 6.7 仿射性与有限满态射

单排用 `python review/editions/build.py r272`。[对照记录和数学复核](R272.md)。

## R273 第四章第四分册 17.4.4 至 17.4.10 完备局部环与重合预概形

单排用 `python review/editions/build.py r273`。[对照记录和数学复核](R273.md)。

## R274 第四章第二分册 2.3.1 至 2.3.6 平坦态射的拓扑性质

单排用 `python review/editions/build.py r274`。[对照记录和数学复核](R274.md)。

## R275 第四章第一分册第零章 19.6.6 及 19.6.7

单排用 `python review/editions/build.py r275`。[对照记录和数学复核](R275.md)。

## R276 第二章第 7 节导言及 7.1.1 至 7.1.4 赋值环与剩余域

单排用 `python review/editions/build.py r276`。[对照记录和数学复核](R276.md)。

## R277 第四章第四分册 17.5.1 至 17.5.4 光滑态射的刻画

单排用 `python review/editions/build.py r277`。[对照记录和数学复核](R277.md)。

## R278 第四章第二分册 2.3.7 至 2.3.9 拟平坦换底及 Zariski 推论

单排用 `python review/editions/build.py r278`。[对照记录和数学复核](R278.md)。

## R279 第四章第一分册第零章 19.7.1 及 19.7.1.1

单排用 `python review/editions/build.py r279`。[对照记录和数学复核](R279.md)。

## R280 第二章 7.1.5 至 7.1.9 一维赋值环与特殊化

单排用 `python review/editions/build.py r280`。[对照记录和数学复核](R280.md)。

## R281 第四章第四分册 17.5.5 至 17.5.8 光滑性、等维性与局部环

单排用 `python review/editions/build.py r281`。[对照记录和数学复核](R281.md)。

## R282 第四章第二分册 2.3.10 至 2.3.15 闭包与商拓扑

单排用 `python review/editions/build.py r282`。[对照记录和数学复核](R282.md)。

## R283 第四章第一分册第零章 19.7.1.2 完备张量积

单排用 `python review/editions/build.py r283`。[对照记录和数学复核](R283.md)。

## R284 第二章 7.2 分离性的赋值判别准则

单排用 `python review/editions/build.py r284`。[对照记录和数学复核](R284.md)。

## R285 第四章第四分册 17.6 平展态射的刻画

单排用 `python review/editions/build.py r285`。[对照记录和数学复核](R285.md)。

## R286 第四章第二分册 2.4.1 至 2.4.5 普遍开态射与平坦态射

单排用 `python review/editions/build.py r286`。[对照记录和数学复核](R286.md)。

## R287 第四章第一分册第零章 19.7.1.3 平坦提升

单排用 `python review/editions/build.py r287`。[对照记录和数学复核](R287.md)。

## R288 第二章 7.3.1 至 7.3.4

单排用 `python review/editions/build.py r288`。[对照记录和数学复核](R288.md)。

## R289 第四章第四分册 17.7.1 至 17.7.7 下降性质

单排用 `python review/editions/build.py r289`。[对照记录和数学复核](R289.md)。

## R290 第四章第二分册 2.4.6 至 2.4.11 普遍开态射与平坦态射

单排用 `python review/editions/build.py r290`。[对照记录和数学复核](R290.md)。

## R291 第四章第一分册第零章 19.7.1.4 和 19.7.1.5

单排用 `python review/editions/build.py r291`。[对照记录和数学复核](R291.md)。

## R292 第二章 7.3.5 至 7.3.7

单排用 `python review/editions/build.py r292`。[对照记录和数学复核](R292.md)。

## R293 第四章第四分册 17.7.8 至 17.7.10 取极限与平展判据

单排用 `python review/editions/build.py r293`。[对照记录和数学复核](R293.md)。

## R294 第四章第二分册 2.5.1 至 2.5.4.1 模层性质的忠实平坦下降

单排用 `python review/editions/build.py r294`。[对照记录和数学复核](R294.md)。

## R295 第四章第一分册第零章 19.7.1.6 至 19.7.3

单排用 `python review/editions/build.py r295`。[对照记录和数学复核](R295.md)。

## R296 第二章 7.3.8 及 7.3.9

单排用 `python review/editions/build.py r296`。[对照记录和数学复核](R296.md)。

## R297 第四章第四分册 17.7.11 纤维上各性质的可构造性

单排用 `python review/editions/build.py r297`。[对照记录和数学复核](R297.md)。

## R298 第四章第二分册 2.5.5 至 2.5.7 下降、长度与满自同态

单排用 `python review/editions/build.py r298`。[对照记录和数学复核](R298.md)。

## R299 第四章第一分册第零章 19.8.1 至 19.8.3 Cohen 代数和素环

单排用 `python review/editions/build.py r299`。[对照记录和数学复核](R299.md)。

## R300 第二章 7.3.10 至 7.3.12 赋值环的中心与整闭包

单排用 `python review/editions/build.py r300`。[对照记录和数学复核](R300.md)。

## R301 第四章第四分册 17.8 及 17.9 纤维判据、平展态射与开浸入

单排用 `python review/editions/build.py r301`。[对照记录和数学复核](R301.md)。

## R302 第四章第二分册 2.5.8 至 2.5.8.9 同构的忠实平坦下降

单排用 `python review/editions/build.py r302`。[对照记录和数学复核](R302.md)。

## R303 第四章第一分册第零章 19.8.4 至 19.8.7

单排用 `python review/editions/build.py r303`。[对照记录和数学复核](R303.md)。

## R304 第二章 7.4.1 至 7.4.6 曲线及整闭包

单排用 `python review/editions/build.py r304`。[对照记录和数学复核](R304.md)。

## R305 第四章第四分册 17.10 光滑态射的相对维数

单排用 `python review/editions/build.py r305`。[对照记录和数学复核](R305.md)。

## R306 第四章第二分册 2.6.1 至 2.6.4 下降的集合论性质及拓扑性质

单排用 `python review/editions/build.py r306`。[对照记录和数学复核](R306.md)。

## R307 第四章第一分册第零章 19.8.8 至 19.8.11

单排用 `python review/editions/build.py r307`。[对照记录和数学复核](R307.md)。

## R308 第二章 7.4.7 至 7.4.12 完备代数曲线

单排用 `python review/editions/build.py r308`。[对照记录和数学复核](R308.md)。

## R309 第四章第四分册 17.11 光滑预概形之间的光滑态射

单排用 `python review/editions/build.py r309`。[对照记录和数学复核](R309.md)。

## R310 第四章第二分册 2.7.1 及 2.7.1.1

单排用 `python review/editions/build.py r310`。[对照记录和数学复核](R310.md)。

## R311 第四章第一分册第零章 19.9 与 19.10

单排用 `python review/editions/build.py r311`。[对照记录和数学复核](R311.md)。

## R312 第二章 7.4.13 至 7.4.19 完备曲线、有理映射及换底

单排用 `python review/editions/build.py r312`。[对照记录和数学复核](R312.md)。

## R313 第四章第四分册 17.12 光滑子预概形与微分光滑态射

单排用 `python review/editions/build.py r313`。[对照记录和数学复核](R313.md)。

## R314 第四章第二分册 2.7.2 至 2.7.3

单排用 `python review/editions/build.py r314`。[对照记录和数学复核](R314.md)。

## R315 第四章第一分册第零章 20.1 导子

单排用 `python review/editions/build.py r315`。[对照记录和数学复核](R315.md)。

## R316 第二章 8.1 爆破的构造

单排用 `python review/editions/build.py r316`。[对照记录和数学复核](R316.md)。

## R317 第四章第四分册 17.13.1 至 17.13.4 横截性

单排用 `python review/editions/build.py r317`。[对照记录和数学复核](R317.md)。

## R318 第四章第二分册 2.8 泛纤维上的商模层、闭子预概形的闭包

单排用 `python review/editions/build.py r318`。[对照记录和数学复核](R318.md)。

## R319 第四章第一分册第零章 20.2 导子的函子性质

单排用 `python review/editions/build.py r319`。[对照记录和数学复核](R319.md)。

## R320 第二章 8.2 分次代数的构造

单排用 `python review/editions/build.py r320`。[对照记录和数学复核](R320.md)。

## R321 第四章第四分册 17.13.5 至 17.13.8 一对横截态射与横截相交

单排用 `python review/editions/build.py r321`。[对照记录和数学复核](R321.md)。

## R322 第四章第二分册 3.1.1 至 3.1.9 相伴素循环及正则截面

单排用 `python review/editions/build.py r322`。[对照记录和数学复核](R322.md)。

## R323 第四章第一分册第零章 20.3 拓扑环上的连续导子

单排用 `python review/editions/build.py r323`。[对照记录和数学复核](R323.md)。

## R324 第二章 8.3.1 至 8.3.5

单排用 `python review/editions/build.py r324`。[对照记录和数学复核](R324.md)。

## R325 第四章第四分册 17.13.9 至 17.13.12 一族横截态射与多重交的余法层

单排用 `python review/editions/build.py r325`。[对照记录和数学复核](R325.md)。

## R326 第四章第二分册 3.1.10 至 3.1.13 及作者增补第 17 项

单排用 `python review/editions/build.py r326`。[对照记录和数学复核](R326.md)。

## R327 第四章第一分册第零章 20.4.1 至 20.4.7

单排用 `python review/editions/build.py r327`。[对照记录和数学复核](R327.md)。

## R328 第二章 8.3.6 至 8.4.4

单排用 `python review/editions/build.py r328`。[对照记录和数学复核](R328.md)。

## R329 第四章第四分册 17.14 光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画

单排用 `python review/editions/build.py r329`。[对照记录和数学复核](R329.md)。

## R330 第四章第二分册 3.2 无冗余分解及作者增补第 18 项

单排用 `python review/editions/build.py r330`。[对照记录和数学复核](R330.md)。

## R331 第四章第一分册第零章 20.4.8 至 20.4.14

单排用 `python review/editions/build.py r331`。[对照记录和数学复核](R331.md)。

## R332 第二章 8.5 及 8.6

单排用 `python review/editions/build.py r332`。[对照记录和数学复核](R332.md)。

## R333 第四章第四分册 17.15.1 至 17.15.7 域上的光滑性与平展坐标

单排用 `python review/editions/build.py r333`。[对照记录和数学复核](R333.md)。

## R334 第四章第二分册 （3.3.1）至（3.3.9）相伴点与平坦性

单排用 `python review/editions/build.py r334`。[对照记录和数学复核](R334.md)。

## R335 第四章第一分册第零章 20.5.1 至 20.5.4

单排用 `python review/editions/build.py r335`。[对照记录和数学复核](R335.md)。

## R336 第二章 8.7.1 至 8.7.8

单排用 `python review/editions/build.py r336`。[对照记录和数学复核](R336.md)。

## R337 第四章第四分册 17.15.8 至 17.15.13 平展坐标、可分闭点与稠密光滑开集

单排用 `python review/editions/build.py r337`。[对照记录和数学复核](R337.md)。

## R338 第四章第二分册 （3.4.1）模去一个截面后的长度及两引理

单排用 `python review/editions/build.py r338`。[对照记录和数学复核](R338.md)。

## R339 第四章第一分册第零章 20.5.5 至 20.5.7

单排用 `python review/editions/build.py r339`。[对照记录和数学复核](R339.md)。

## R340 第二章 8.8.1 至 8.8.6

单排用 `python review/editions/build.py r340`。[对照记录和数学复核](R340.md)。

## R341 第四章第四分册 17.15.14 至 17.15.15 一维预概形的正规化与光滑性判据

单排用 `python review/editions/build.py r341`。[对照记录和数学复核](R341.md)。

## R342 第四章第二分册 （3.4.2）至（3.4.9）模去正则元与参数系

单排用 `python review/editions/build.py r342`。[对照记录和数学复核](R342.md)。

## R343 第四章第一分册第零章（20.5.8）至（20.5.11）形式平展、局部化与商代数的微分

单排用 `python review/editions/build.py r343`。[对照记录和数学复核](R343.md)。

## R344 第二章 8.9.1 至 8.9.4

单排用 `python review/editions/build.py r344`。[对照记录和数学复核](R344.md)。

## R345 第四章第四分册 17.16 平坦态射或光滑态射的拟截面

单排用 `python review/editions/build.py r345`。[对照记录和数学复核](R345.md)。

## R346 第四章第二分册 （4.1.1）至（4.1.5）代数预概形的维数

单排用 `python review/editions/build.py r346`。[对照记录和数学复核](R346.md)。

## R347 第四章第一分册第零章（20.5.12）至（20.5.15）商代数的微分正合列与分裂条件

单排用 `python review/editions/build.py r347`。[对照记录和数学复核](R347.md)。

## R348 第二章 8.10.1–8.10.7 Grauert 丰沛性判别准则的证明

单排用 `python review/editions/build.py r348`。[对照记录和数学复核](R348.md)。

## R349 第四章第四分册 18.1 一种值得注意的范畴等价

单排用 `python review/editions/build.py r349`。[对照记录和数学复核](R349.md)。

## R350 第四章第二分册 （4.2.1）至（4.2.10）代数预概形上的相伴素循环

单排用 `python review/editions/build.py r350`。[对照记录和数学复核](R350.md)。

## R351 第四章第一分册第零章（20.6.1）至（20.6.6）非完美性模及两项复形

单排用 `python review/editions/build.py r351`。[对照记录和数学复核](R351.md)。

## R352 第二章 8.11.1–8.11.8 收缩的唯一性

单排用 `python review/editions/build.py r352`。[对照记录和数学复核](R352.md)。

## R353 第四章第四分册 18.2 平展覆盖

单排用 `python review/editions/build.py r353`。[对照记录和数学复核](R353.md)。

## R354 第四章第二分册 （4.3.1）至（4.4.6）域的张量积与代数闭域上的分支

单排用 `python review/editions/build.py r354`。[对照记录和数学复核](R354.md)。

## R355 第四章第一分册第零章（20.6.7）至（20.6.13）特征同态的构造与双射判据

单排用 `python review/editions/build.py r355`。[对照记录和数学复核](R355.md)。

## R356 第二章 8.12.1–8.12.10 投影锥上的拟凝聚层

单排用 `python review/editions/build.py r356`。[对照记录和数学复核](R356.md)。

## R357 第四章第四分册 18.3 有限平展代数

单排用 `python review/editions/build.py r357`。[对照记录和数学复核](R357.md)。

## R358 第四章第二分册 （4.5.1）至（4.5.14）几何不可约性和几何连通性

单排用 `python review/editions/build.py r358`。[对照记录和数学复核](R358.md)。

## R359 第四章第一分册第零章（20.6.14）至（20.6.19）非完美性模的正合列与域扩张

单排用 `python review/editions/build.py r359`。[对照记录和数学复核](R359.md)。

## R360 第二章 8.13.1–8.13.4 子层与闭子概形的射影闭包

单排用 `python review/editions/build.py r360`。[对照记录和数学复核](R360.md)。

## R361 第四章第四分册 18.4.1 至 18.4.5 单生成代数与可分多项式

单排用 `python review/editions/build.py r361`。[对照记录和数学复核](R361.md)。

## R362 第四章第二分册 （4.5.15）至（4.5.21）几何连通性与不可约分支的下降

单排用 `python review/editions/build.py r362`。[对照记录和数学复核](R362.md)。

## R363 第四章第一分册第零章（20.6.20）至（20.6.23）域扩张、张量后的核与商环正合列

单排用 `python review/editions/build.py r363`。[对照记录和数学复核](R363.md)。

## R364 第二章 8.14.1–8.14.7 分次模的相伴层及典范同态

单排用 `python review/editions/build.py r364`。[对照记录和数学复核](R364.md)。

## R365 第四章第四分册 18.4.6 至 18.4.7 谢瓦莱定理与形式非分歧态射的局部分解

单排用 `python review/editions/build.py r365`。[对照记录和数学复核](R365.md)。

## R366 第四章第二分册 （4.6.1）至（4.6.13）几何约化性及逐点判据

单排用 `python review/editions/build.py r366`。[对照记录和数学复核](R366.md)。

## R367 第四章第一分册第零章（20.6.24）至（20.6.26）相对扩张及两项复形的同伦等价

单排用 `python review/editions/build.py r367`。[对照记录和数学复核](R367.md)。

## R368 第二章 8.14.8–8.14.14 周期分次代数与有限性

单排用 `python review/editions/build.py r368`。[对照记录和数学复核](R368.md)。

## R369 第四章第四分册 18.4.8 至 18.4.13 平展换底与平坦性

单排用 `python review/editions/build.py r369`。[对照记录和数学复核](R369.md)。

## R370 第四章第二分册 （4.6.14）至（4.6.22）几何逐点整性与凝聚模层

单排用 `python review/editions/build.py r370`。[对照记录和数学复核](R370.md)。

## R371 第四章第一分册第零章（20.7.1）至（20.7.7）连续微分与形式左逆

单排用 `python review/editions/build.py r371`。[对照记录和数学复核](R371.md)。

## R372 第二章 书末参考文献（续）及记号索引

单排用 `python review/editions/build.py r372`。[对照记录和数学复核](R372.md)。

## R373 第四章第四分册 18.4.14 有限代数的平展判据

单排用 `python review/editions/build.py r373`。[对照记录和数学复核](R373.md)。

## R374 第四章第二分册 （4.7.1）至（4.7.5）准素分解中的重数

单排用 `python review/editions/build.py r374`。[对照记录和数学复核](R374.md)。

## R375 第四章第一分册第零章（20.7.8）至（20.7.13）商拓扑、扩张与特征同态

单排用 `python review/editions/build.py r375`。[对照记录和数学复核](R375.md)。

## R376 第二章 术语索引及原印逐项中法对照

单排用 `python review/editions/build.py r376`。[对照记录和数学复核](R376.md)。

## R377 第四章第四分册 18.5.1 至 18.5.3 截面函子与幂等元

单排用 `python review/editions/build.py r377`。[对照记录和数学复核](R377.md)。

## R378 第四章第二分册 （4.7.6）至（4.7.13）几何长度与总重数

单排用 `python review/editions/build.py r378`。[对照记录和数学复核](R378.md)。

## R379 第四章第一分册第零章（20.7.14）至（20.7.17）微分模的分离完备化

单排用 `python review/editions/build.py r379`。[对照记录和数学复核](R379.md)。

## R380 第二章 原著目录与收稿日期

单排用 `python review/editions/build.py r380`。[对照记录和数学复核](R380.md)。

## R381 第四章第四分册 18.5.4 至 18.5.10 亨泽尔对与截面的延拓

单排用 `python review/editions/build.py r381`。[对照记录和数学复核](R381.md)。

## R382 第四章第二分册 （4.8.1）至（4.8.15）定义域

单排用 `python review/editions/build.py r382`。[对照记录和数学复核](R382.md)。

## R383 第四章第一分册第零章（20.7.18）至（20.7.20）完备微分的左逆与商环

单排用 `python review/editions/build.py r383`。[对照记录和数学复核](R383.md)。

## R384 第二章 勘误与增补（清单一）上篇及局部赋环空间

单排用 `python review/editions/build.py r384`。[对照记录和数学复核](R384.md)。

## R385 第四章第四分册 18.5.11 至 18.5.12 亨泽尔判据与截面提升

单排用 `python review/editions/build.py r385`。[对照记录和数学复核](R385.md)。

## R386 第四章第二分册 （4.9.1）至（4.9.7）预概形的子集的定义域

单排用 `python review/editions/build.py r386`。[对照记录和数学复核](R386.md)。

## R387 第四章第一分册第零章第 21 节题及（21.1.1）至（21.1.6.1）特征与 Frobenius 同态

单排用 `python review/editions/build.py r387`。[对照记录和数学复核](R387.md)。

## R388 第二章 勘误与增补（清单一）下篇及底本末页

单排用 `python review/editions/build.py r388`。[对照记录和数学复核](R388.md)。

## R389 第四章第四分册 18.5.13 至 18.5.19 亨泽尔引理与有限平展代数

单排用 `python review/editions/build.py r389`。[对照记录和数学复核](R389.md)。

## R390 第四章第二分册 （5.1.1）至（5.1.13）预概形的维数

单排用 `python review/editions/build.py r390`。[对照记录和数学复核](R390.md)。

## R391 第四章第一分册第零章（21.1.7）至（21.1.10）p-生成系与 p-基

单排用 `python review/editions/build.py r391`。[对照记录和数学复核](R391.md)。

## R392 第四章第三分册卷首与（8.1.1）至（8.1.3）预概形射影极限导言

单排用 `python review/editions/build.py r392`。[对照记录和数学复核](R392.md)。

## R393 第四章第四分册 18.6.1 至 18.6.5 本质平展代数和亨泽尔化

单排用 `python review/editions/build.py r393`。[对照记录和数学复核](R393.md)。

## R394 第四章第二分册 （5.2.1）至（5.4.3）代数预概形、模层支集与态射像的维数

单排用 `python review/editions/build.py r394`。[对照记录和数学复核](R394.md)。

## R395 第四章第一分册第零章（21.2.1）至（21.2.8）p-基与形式光滑性

单排用 `python review/editions/build.py r395`。[对照记录和数学复核](R395.md)。

## R396 第四章第三分册（8.2.1）至（8.2.7）相对射影极限与换底

单排用 `python review/editions/build.py r396`。[对照记录和数学复核](R396.md)。

## R397 第四章第四分册 18.6.6 至 18.6.8 亨泽尔化的泛性质、半局部环与整扩张

单排用 `python review/editions/build.py r397`。[对照记录和数学复核](R397.md)。

## R398 第四章第二分册 （5.5.1）至（5.5.8）有限型态射的维数公式

单排用 `python review/editions/build.py r398`。[对照记录和数学复核](R398.md)。

## R399 第四章第一分册第零章（21.3.1）至（21.3.6）p-基与非完美性模

单排用 `python review/editions/build.py r399`。[对照记录和数学复核](R399.md)。

## R400 第四章第三分册（8.2.8）至（8.3.4）底空间、结构层与可构造子集

单排用 `python review/editions/build.py r400`。[对照记录和数学复核](R400.md)。

## R401 第四章第四分册 18.6.9 至 18.6.11 亨泽尔化的纤维和相伴素理想

单排用 `python review/editions/build.py r401`。[对照记录和数学复核](R401.md)。

## R402 第四章第二分册 （5.6.1）至（5.6.7）维数公式与普遍悬链环

单排用 `python review/editions/build.py r402`。[对照记录和数学复核](R402.md)。

## R403 第四章第一分册第零章（21.4.0）至（21.4.8）域扩张的 p-基与微分判据

单排用 `python review/editions/build.py r403`。[对照记录和数学复核](R403.md)。

## R404 第四章第三分册（8.3.5）至（8.3.13）像与可构造子集的下降

单排用 `python review/editions/build.py r404`。[对照记录和数学复核](R404.md)。

## R405 第四章第四分册 18.6.12 至 18.6.15 单支性和亨泽尔局部环的诺特逼近

单排用 `python review/editions/build.py r405`。[对照记录和数学复核](R405.md)。

## R406 第四章第二分册 （5.6.8）至（5.6.11）维数界与悬链而非普遍悬链的例子

单排用 `python review/editions/build.py r406`。[对照记录和数学复核](R406.md)。

## R407 第四章第一分册第零章（21.5.1）至（21.5.3）可分性判据和 Cohen 提升的唯一性

单排用 `python review/editions/build.py r407`。[对照记录和数学复核](R407.md)。

## R408 第四章第三分册（8.4.1）至（8.4.6）不可约性与连通性判据

单排用 `python review/editions/build.py r408`。[对照记录和数学复核](R408.md)。

## R409 第四章第四分册 18.7 亨泽尔化与卓越环

单排用 `python review/editions/build.py r409`。[对照记录和数学复核](R409.md)。

## R410 第四章第二分册 （5.7.1）至（5.7.8）深度与性质（Sₖ）

单排用 `python review/editions/build.py r410`。[对照记录和数学复核](R410.md)。

## R411 第四章第一分册第零章（21.6.1）至（21.6.6）扩张的可容许域

单排用 `python review/editions/build.py r411`。[对照记录和数学复核](R411.md)。

## R412 第四章第三分册（8.5.1）至（8.5.3）有限表示模及同态的下降

单排用 `python review/editions/build.py r412`。[对照记录和数学复核](R412.md)。

## R413 第四章第四分册 18.8.1 至 18.8.7 严格局部环与严格亨泽尔化

单排用 `python review/editions/build.py r413`。[对照记录和数学复核](R413.md)。

## R414 第四章第二分册 （5.7.9）至（5.8.6）限制标量下的深度与 Serre 正规性判据

单排用 `python review/editions/build.py r414`。[对照记录和数学复核](R414.md)。

## R415 第四章第一分册第零章（21.7.1）至（21.7.5）Cartier 等式

单排用 `python review/editions/build.py r415`。[对照记录和数学复核](R415.md)。

## R416 第四章第三分册（8.5.4）至（8.5.11）正合性与有限表示商模

单排用 `python review/editions/build.py r416`。[对照记录和数学复核](R416.md)。

## R417 第四章第四分册 18.8.8 至 18.8.9 严格亨泽尔化的泛性质和自同构

单排用 `python review/editions/build.py r417`。[对照记录和数学复核](R417.md)。

## R418 第四章第二分册 （5.9.1）至（5.9.12）Z-纯模与 Z-闭模

单排用 `python review/editions/build.py r418`。[对照记录和数学复核](R418.md)。

## R419 第四章第一分册第零章（21.8.1）至（21.8.3）可容许性判据

单排用 `python review/editions/build.py r419`。[对照记录和数学复核](R419.md)。

## R420 第四章第三分册8.6 有限表示子预概形与 8.7 约化性、整性

单排用 `python review/editions/build.py r420`。[对照记录和数学复核](R420.md)。

## R421 第四章第四分册 （18.8.10）及（18.8.11）严格亨泽尔化与有限代数

单排用 `python review/editions/build.py r421`。[对照记录和数学复核](R421.md)。

## R422 第四章第二分册 （5.10.1）至（5.10.9）深度、Z-闭性与连通性

单排用 `python review/editions/build.py r422`。[对照记录和数学复核](R422.md)。

## R423 第四章第一分册第零章（21.8.4）至（21.8.8）可容许子域与幂级数环的分式域

单排用 `python review/editions/build.py r423`。[对照记录和数学复核](R423.md)。

## R424 第四章第三分册（8.8.1）和（8.8.2，i）的证明

单排用 `python review/editions/build.py r424`。[对照记录和数学复核](R424.md)。

## R425 第四章第四分册 （18.8.12）至（18.8.18）几何单支性与滤过归纳极限

单排用 `python review/editions/build.py r425`。[对照记录和数学复核](R425.md)。

## R426 第四章第二分册 （5.10.10）至（5.10.17）Z-闭包与性质 S₂

单排用 `python review/editions/build.py r426`。[对照记录和数学复核](R426.md)。

## R427 第四章第一分册第零章（21.9.1）至（21.9.5）形式幂级数环中的完备微分模

单排用 `python review/editions/build.py r427`。[对照记录和数学复核](R427.md)。

## R428 第四章第三分册（8.8.2.4）至（8.8.3）同构、粘合与有限射影极限

单排用 `python review/editions/build.py r428`。[对照记录和数学复核](R428.md)。

## R429 第四章第四分册 18.9 节题至（18.9.5）形式纤维的几何整性与开闭子集

单排用 `python review/editions/build.py r429`。[对照记录和数学复核](R429.md)。

## R430 第四章第二分册 （5.11.1）至（5.11.7）Z-闭包的凝聚性判据

单排用 `python review/editions/build.py r430`。[对照记录和数学复核](R430.md)。

## R431 第四章第一分册第零章（21.9.6）形式幂级数域的微分秩与可容许性缺陷

单排用 `python review/editions/build.py r431`。[对照记录和数学复核](R431.md)。

## R432 第四章第三分册8.9 消去诺特性假设的初步应用

单排用 `python review/editions/build.py r432`。[对照记录和数学复核](R432.md)。

## R433 第四章第四分册 （18.9.6）形式纤维与三个历史问题

单排用 `python review/editions/build.py r433`。[对照记录和数学复核](R433.md)。

## R434 第四章第二分册 （5.12.1）至（5.12.10）单元素商与广中引理

单排用 `python review/editions/build.py r434`。[对照记录和数学复核](R434.md)。

## R435 第四章第一分册第零章（21.9.7）至（21.9.8）有限性反例与完备微分模的秩下界

单排用 `python review/editions/build.py r435`。[对照记录和数学复核](R435.md)。

## R436 第四章第三分册（8.10.1）至（8.10.4）开性、支配性、分离性及作者更正

单排用 `python review/editions/build.py r436`。[对照记录和数学复核](R436.md)。

## R437 第四章第四分册 （18.9.7）至（18.9.7.2）几何单支性与泛纤维的连通性

单排用 `python review/editions/build.py r437`。[对照记录和数学复核](R437.md)。

## R438 第四章第二分册 （5.13.1）至（5.13.8）滤过归纳极限

单排用 `python review/editions/build.py r438`。[对照记录和数学复核](R438.md)。

## R439 第四章第一分册第零章第 22 节导言及（22.1.1）至（22.1.3）形式光滑性的提升

单排用 `python review/editions/build.py r439`。[对照记录和数学复核](R439.md)。

## R440 第四章第三分册（8.10.5）态射性质的下降与拟有限情形补证

单排用 `python review/editions/build.py r440`。[对照记录和数学复核](R440.md)。

## R441 第四章第四分册 （18.9.7.3）至（18.9.7.6）穿孔局部谱与正则函数的延拓

单排用 `python review/editions/build.py r441`。[对照记录和数学复核](R441.md)。

## R442 第四章第二分册 第 6 节导言与（6.1.1）至（6.2.4）维数和射影维数

单排用 `python review/editions/build.py r442`。[对照记录和数学复核](R442.md)。

## R443 第四章第一分册第零章（22.1.4）阿廷局部环上的形式光滑性判据

单排用 `python review/editions/build.py r443`。[对照记录和数学复核](R443.md)。

## R444 第四章第三分册（8.10.5.1）至（8.10.5.2）Chow 引理与丰沛性下降

单排用 `python review/editions/build.py r444`。[对照记录和数学复核](R444.md)。

## R445 第四章第四分册 （18.9.7.7）及（18.9.7.8）闭纤维中的闭集与连通性

单排用 `python review/editions/build.py r445`。[对照记录和数学复核](R445.md)。

## R446 第四章第二分册 （6.3.1）至（6.4.3）深度与性质 Sₖ

单排用 `python review/editions/build.py r446`。[对照记录和数学复核](R446.md)。

## R447 第四章第一分册第零章（22.2.1）至（22.2.4）形式光滑局部代数的微分刻画

单排用 `python review/editions/build.py r447`。[对照记录和数学复核](R447.md)。

## R448 第四章第三分册（8.11.1）至（8.11.6）拟有限、闭浸入与普遍同胚

单排用 `python review/editions/build.py r448`。[对照记录和数学复核](R448.md)。

## R449 第四章第四分册 （18.9.8）至（18.9.11）亨泽尔底上的几何连通性

单排用 `python review/editions/build.py r449`。[对照记录和数学复核](R449.md)。

## R450 第四章第二分册 （6.5.1）至（6.6.2）性质 Rₖ 与传递性

单排用 `python review/editions/build.py r450`。[对照记录和数学复核](R450.md)。

## R451 第四章第一分册第零章（22.2.5）至（22.2.6）形式光滑完备局部代数的分类

单排用 `python review/editions/build.py r451`。[对照记录和数学复核](R451.md)。

## R452 第四章第三分册（8.12.1）至（8.12.5）闭像与伪有限态射

单排用 `python review/editions/build.py r452`。[对照记录和数学复核](R452.md)。

## R453 第四章第四分册 18.10 节题至（18.10.3）几何单支底上的平展判据

单排用 `python review/editions/build.py r453`。[对照记录和数学复核](R453.md)。

## R454 第四章第二分册 （6.7.1）至（6.7.8）代数预概形的基变换

单排用 `python review/editions/build.py r454`。[对照记录和数学复核](R454.md)。

## R455 第四章第一分册第零章（22.2.7）至（22.2.11）相对形式光滑与平凡扩张

单排用 `python review/editions/build.py r455`。[对照记录和数学复核](R455.md)。

## R456 第四章第三分册（8.12.6）至（8.12.8）扎里斯基主定理及推广

单排用 `python review/editions/build.py r456`。[对照记录和数学复核](R456.md)。

## R457 第四章第四分册 （18.10.3.1）至（18.10.6）无限直线链与纤维维数判据

单排用 `python review/editions/build.py r457`。[对照记录和数学复核](R457.md)。

## R458 第四章第二分册 （6.8.1）至（6.8.8）正则、正规、约化和光滑态射

单排用 `python review/editions/build.py r458`。[对照记录和数学复核](R458.md)。

## R459 第四章第一分册第零章（22.3.1）至（22.3.4）局部环与完备化

单排用 `python review/editions/build.py r459`。[对照记录和数学复核](R459.md)。

## R460 第四章第三分册（8.12.9）至（8.12.12）局部拟有限态射与正规点

单排用 `python review/editions/build.py r460`。[对照记录和数学复核](R460.md)。

## R461 第四章第四分册 （18.10.7）至（18.10.9）平展分支与整闭包

单排用 `python review/editions/build.py r461`。[对照记录和数学复核](R461.md)。

## R462 第四章第二分册 （6.9.1）至（6.10.4）泛平坦性与法向平坦性

单排用 `python review/editions/build.py r462`。[对照记录和数学复核](R462.md)。

## R463 第四章第一分册第零章（22.4.1）至（22.4.4）平方零极大理想与有限扩张

单排用 `python review/editions/build.py r463`。[对照记录和数学复核](R463.md)。

## R464 第四章第三分册（8.13.1）至（8.13.6）用 pro-对象表述

单排用 `python review/editions/build.py r464`。[对照记录和数学复核](R464.md)。

## R465 第四章第四分册 （18.10.10）至（18.10.15）非分歧代数与判别式

单排用 `python review/editions/build.py r465`。[对照记录和数学复核](R465.md)。

## R466 第四章第二分册 （6.10.5）与（6.10.6）法向平坦性及维数、深度和余深度

单排用 `python review/editions/build.py r466`。[对照记录和数学复核](R466.md)。

## R467 第四章第一分册第零章（22.4.5）与（22.4.6）平方为零的理想与特征同态

单排用 `python review/editions/build.py r467`。[对照记录和数学复核](R467.md)。

## R468 第四章第三分册（8.14.1）至（8.14.3）由可表函子刻画局部有限表示性

单排用 `python review/editions/build.py r468`。[对照记录和数学复核](R468.md)。

## R469 第四章第四分册 （18.10.16）孤立点的可分次数与有限平展判据

单排用 `python review/editions/build.py r469`。[对照记录和数学复核](R469.md)。

## R470 第四章第二分册 （6.11.1）至（6.11.9）余深度与 Serre 条件的开集判据

单排用 `python review/editions/build.py r470`。[对照记录和数学复核](R470.md)。

## R471 第四章第一分册第零章（22.4.7）至（22.4.7.4）特征同态单射与余切空间同秩

单排用 `python review/editions/build.py r471`。[对照记录和数学复核](R471.md)。

## R472 第四章第三分册第 9 节导言及（9.1.1）至（9.1.6）有限扩张原理

单排用 `python review/editions/build.py r472`。[对照记录和数学复核](R472.md)。

## R473 第四章第四分册 （18.9.6，ii）泛形式纤维不连通的译者反例（待外审）

单排用 `python review/editions/build.py r473`。[对照记录和数学复核](R473.md)。

## R474 第四章第二分册 （6.12.1）至（6.12.10）正则点集为开集的永田判据

单排用 `python review/editions/build.py r474`。[对照记录和数学复核](R474.md)。

## R475 第四章第一分册第零章（22.4.8）模 p 后的特征同态

单排用 `python review/editions/build.py r475`。[对照记录和数学复核](R475.md)。

## R476 第四章第三分册（9.2.1）至（9.2.6.2）可构造性质及纤维维数

单排用 `python review/editions/build.py r476`。[对照记录和数学复核](R476.md)。

## R477 第四章第四分册 （18.10.17）平展局部化与几何点数的单调性

单排用 `python review/editions/build.py r477`。[对照记录和数学复核](R477.md)。

## R478 第四章第二分册 （6.13.1）至（6.13.7）正规点集为开集的判据

单排用 `python review/editions/build.py r478`。[对照记录和数学复核](R478.md)。

## R479 第四章第一分册第零章（22.5.1）至（22.5.4）有限局部扩张的正则性

单排用 `python review/editions/build.py r479`。[对照记录和数学复核](R479.md)。

## R480 第四章第三分册（9.3.1）至（9.3.6）代数预概形态射的可构造性质

单排用 `python review/editions/build.py r480`。[对照记录和数学复核](R480.md)。

## R481 第四章第四分册 （18.10.18）至（18.10.20）双有理平展态射与有理截面

单排用 `python review/editions/build.py r481`。[对照记录和数学复核](R481.md)。

## R482 第四章第二分册 （6.14.1）及（6.14.2）正规态射的基变换与整闭包

单排用 `python review/editions/build.py r482`。[对照记录和数学复核](R482.md)。

## R483 第四章第一分册第零章（22.5.5）至（22.5.7）有限纯不可分扩张与正则性

单排用 `python review/editions/build.py r483`。[对照记录和数学复核](R483.md)。

## R484 第四章第三分册（9.4.1）至（9.4.6）纤维正合性与上同调

单排用 `python review/editions/build.py r484`。[对照记录和数学复核](R484.md)。

## R485 第四章第四分册 （18.10.21）几何单支底上的光滑判据

单排用 `python review/editions/build.py r485`。[对照记录和数学复核](R485.md)。

## R486 第四章第二分册 （6.14.3）至（6.14.5）基变换与整闭包

单排用 `python review/editions/build.py r486`。[对照记录和数学复核](R486.md)。

## R487 第四章第一分册第零章（22.5.8）至（22.5.10）几何正则性和形式光滑性

单排用 `python review/editions/build.py r487`。[对照记录和数学复核](R487.md)。

## R488 第四章第三分册（9.4.7）至（9.4.9）局部自由及挠与无挠

单排用 `python review/editions/build.py r488`。[对照记录和数学复核](R488.md)。

## R489 第四章第四分册 （18.11.1）与（18.11.2）完备微分模和分式域的微分

单排用 `python review/editions/build.py r489`。[对照记录和数学复核](R489.md)。

## R490 第四章第二分册 （6.15.1）至（6.15.5）几何单支预概形

单排用 `python review/editions/build.py r490`。[对照记录和数学复核](R490.md)。

## R491 第四章第一分册第零章（22.6.1）至（22.6.3）形式光滑性的雅可比判据

单排用 `python review/editions/build.py r491`。[对照记录和数学复核](R491.md)。

## R492 第四章第三分册（9.5.1）至（9.5.7）拓扑性质的可构造性

单排用 `python review/editions/build.py r492`。[对照记录和数学复核](R492.md)。

## R493 第四章第四分册 （18.11.3）完备微分模的秩与正特征情形

单排用 `python review/editions/build.py r493`。[对照记录和数学复核](R493.md)。

## R494 第四章第二分册 （6.15.6）至（6.15.11）几何单支性与换底

单排用 `python review/editions/build.py r494`。[对照记录和数学复核](R494.md)。

## R495 第四章第一分册第零章（22.6.4）至（22.6.6）形式光滑性与局部化

单排用 `python review/editions/build.py r495`。[对照记录和数学复核](R495.md)。

## R496 第四章第三分册（9.6.1）至（9.6.7）态射及相对丰沛性的可构造性

单排用 `python review/editions/build.py r496`。[对照记录和数学复核](R496.md)。

## R497 第四章第四分册 （18.11.3.3）与（18.11.3.4）局部参数系的提升

单排用 `python review/editions/build.py r497`。[对照记录和数学复核](R497.md)。

## R498 第四章第二分册 第 7 节引言及（7.1.1）至（7.1.6）形式等维性

单排用 `python review/editions/build.py r498`。[对照记录和数学复核](R498.md)。

## R499 第四章第一分册第零章（22.6.7）与（22.6.8）Zariski 雅可比判据

单排用 `python review/editions/build.py r499`。[对照记录和数学复核](R499.md)。

## R500 第四章第三分册（9.7.1）至（9.7.6）分支、几何不可约多项式及嵌入相伴素循环

单排用 `python review/editions/build.py r500`。[对照记录和数学复核](R500.md)。

## R501 第四章第四分册 （18.11.3.5）至（18.11.4）完备微分的正合列与任意扩域

单排用 `python review/editions/build.py r501`。[对照记录和数学复核](R501.md)。

## R502 第四章第二分册 （7.1.7）至（7.1.13）形式悬链环

单排用 `python review/editions/build.py r502`。[对照记录和数学复核](R502.md)。

## R503 第四章第一分册第零章（22.6.9）有限纯不可分重数与雅可比判据的加强

单排用 `python review/editions/build.py r503`。[对照记录和数学复核](R503.md)。

## R504 第四章第三分册（9.7.7）至（9.7.12）纤维的四种几何性质与分支

单排用 `python review/editions/build.py r504`。[对照记录和数学复核](R504.md)。

## R505 第四章第四分册 （18.11.5）至（18.11.7）微分生成元与非分歧参数

单排用 `python review/editions/build.py r505`。[对照记录和数学复核](R505.md)。

## R506 第四章第二分册 （7.2.1）至（7.2.4）严格等维与凝聚性判据

单排用 `python review/editions/build.py r506`。[对照记录和数学复核](R506.md)。

## R507 第四章第一分册第零章（22.7.1）与（22.7.2）Nagata 雅可比判据

单排用 `python review/editions/build.py r507`。[对照记录和数学复核](R507.md)。

## R508 第四章第三分册（9.8.1）至（9.8.5）泛纤维邻域中的准素分解

单排用 `python review/editions/build.py r508`。[对照记录和数学复核](R508.md)。

## R509 第四章第四分册 （18.11.8）至（18.11.10）完备扩域上的正则性判据

单排用 `python review/editions/build.py r509`。[对照记录和数学复核](R509.md)。

## R510 第四章第二分册 （7.2.5）至（7.2.10）严格形式悬链定理与历史问题

单排用 `python review/editions/build.py r510`。[对照记录和数学复核](R510.md)。

## R511 第四章第一分册第零章（22.7.3）完备诺特局部环的雅可比判据

单排用 `python review/editions/build.py r511`。[对照记录和数学复核](R511.md)。

## R512 第四章第三分册（9.8.6）至（9.8.9.1）几何长度与准素骨架

单排用 `python review/editions/build.py r512`。[对照记录和数学复核](R512.md)。

## R513 第四章第四分册 （18.11.11）至（18.11.12.1）纯不可分扩域与完美闭包

单排用 `python review/editions/build.py r513`。[对照记录和数学复核](R513.md)。

## R514 第四章第二分册 （7.3.1）至（7.3.10）形式纤维与态射的性质

单排用 `python review/editions/build.py r514`。[对照记录和数学复核](R514.md)。

## R515 第四章第一分册第零章（22.7.4）至（22.7.7）形式光滑点的开性与有限性反例

单排用 `python review/editions/build.py r515`。[对照记录和数学复核](R515.md)。

## R516 第四章第三分册（9.9.1）与（9.9.2）纤维的局部性质

单排用 `python review/editions/build.py r516`。[对照记录和数学复核](R516.md)。

## R517 第四章第四分册 18.12 节题至（18.12.3）平展局部化与有限纤维

单排用 `python review/editions/build.py r517`。[对照记录和数学复核](R517.md)。

## R518 第四章第二分册 （7.3.11）至（7.3.19）形式纤维的检验与历史问题

单排用 `python review/editions/build.py r518`。[对照记录和数学复核](R518.md)。

## R519 第四章第一分册第零章（23.1.1）至（23.1.3）日本环与 Tate 定理

单排用 `python review/editions/build.py r519`。[对照记录和数学复核](R519.md)。

## R520 第四章第三分册（9.9.3）至（9.9.6）纤维的几何性质与同调消失

单排用 `python review/editions/build.py r520`。[对照记录和数学复核](R520.md)。

## R521 第四章第四分册 （18.12.4）至（18.12.11）及整态射问题的后续解答

单排用 `python review/editions/build.py r521`。[对照记录和数学复核](R521.md)。

## R522 第四章第二分册 （7.4.1）至（7.4.4.2）形式纤维性质的保持性

单排用 `python review/editions/build.py r522`。[对照记录和数学复核](R522.md)。

## R523 第四章第一分册第零章（23.1.4）至（23.1.7）完备局部整环的日本性

单排用 `python review/editions/build.py r523`。[对照记录和数学复核](R523.md)。

## R524 第四章第三分册`10 引言及 10.1 甚稠密子集

单排用 `python review/editions/build.py r524`。[对照记录和数学复核](R524.md)。

## R525 第四章第四分册 （18.12.12）至（18.12.15）Zariski 主定理与整闭包的平展换底

单排用 `python review/editions/build.py r525`。[对照记录和数学复核](R525.md)。

## R526 第四章第二分册 （7.4.5）至（7.4.8）一般诺特环的形式纤维与三问

单排用 `python review/editions/build.py r526`。[对照记录和数学复核](R526.md)。

## R527 第四章第一分册第零章（23.2.1）至（23.2.6）几何单支与整闭包

单排用 `python review/editions/build.py r527`。[对照记录和数学复核](R527.md)。

## R528 第四章第三分册10.2 拟同胚

单排用 `python review/editions/build.py r528`。[对照记录和数学复核](R528.md)。

## R529 第四章第四分册 （18.12.16）至（18.12.17）相对丰沛与拟有限态射

单排用 `python review/editions/build.py r529`。[对照记录和数学复核](R529.md)。

## R530 第四章第二分册 （7.5.0）至（7.5.2）P-态射的判据

单排用 `python review/editions/build.py r530`。[对照记录和数学复核](R530.md)。

## R531 第四章第一分册第零章（23.2.7）及（23.2.7.1）Mori 命题和离散赋值环表示

单排用 `python review/editions/build.py r531`。[对照记录和数学复核](R531.md)。

## R532 第四章第三分册10.3 至（10.4.11）雅各布森空间与根式自态射

单排用 `python review/editions/build.py r532`。[对照记录和数学复核](R532.md)。

## R533 第四章第四分册 第 19 节题至（19.1.4）正则浸入与横截余维

单排用 `python review/editions/build.py r533`。[对照记录和数学复核](R533.md)。

## R534 第四章第二分册 （7.5.3）至（7.5.4）P-态射判据的八例与四则附注

单排用 `python review/editions/build.py r534`。[对照记录和数学复核](R534.md)。

## R535 第四章第一分册第零章（23.2.8）至（23.2.10）高度一局部环的交

单排用 `python review/editions/build.py r535`。[对照记录和数学复核](R535.md)。

## R536 第四章第三分册作者增补（10.4.12）至（10.4.14）及两则反例

单排用 `python review/editions/build.py r536`。[对照记录和数学复核](R536.md)。

## R537 第四章第四分册 （19.1.5）正则浸入的换底与复合

单排用 `python review/editions/build.py r537`。[对照记录和数学复核](R537.md)。

## R538 第四章第二分册 （7.5.5）至（7.5.8）完备张量积

单排用 `python review/editions/build.py r538`。[对照记录和数学复核](R538.md)。

## R539 第四章第一分册正文章题、内容提要与导言

单排用 `python review/editions/build.py r539`。[对照记录和数学复核](R539.md)。

## R540 第四章第三分册10.5 诺特雅各布森预概形

单排用 `python review/editions/build.py r540`。[对照记录和数学复核](R540.md)。

## R541 第四章第四分册 （19.1.6）至（19.1.8）正则理想、复合与下降

单排用 `python review/editions/build.py r541`。[对照记录和数学复核](R541.md)。

## R542 第四章第二分册 （7.6.1）至（7.6.7）局部日本环

单排用 `python review/editions/build.py r542`。[对照记录和数学复核](R542.md)。

## R543 第四章第一分册正文第 1 节题及（1.1.1）至（1.1.4）拟紧态射

单排用 `python review/editions/build.py r543`。[对照记录和数学复核](R543.md)。

## R544 第四章第三分册10.6 雅各布森预概形中的维数

单排用 `python review/editions/build.py r544`。[对照记录和数学复核](R544.md)。

## R545 第四章第四分册 （19.2.1）至（19.2.5）横截正则浸入

单排用 `python review/editions/build.py r545`。[对照记录和数学复核](R545.md)。

## R546 第四章第二分册 （7.7.1）至（7.7.4）普遍日本环

单排用 `python review/editions/build.py r546`。[对照记录和数学复核](R546.md)。

## R547 第四章第一分册正文（1.1.5）至（1.2.4）极大点与拟分离态射

单排用 `python review/editions/build.py r547`。[对照记录和数学复核](R547.md)。

## R548 第四章第三分册10.7 例与反例

单排用 `python review/editions/build.py r548`。[对照记录和数学复核](R548.md)。

## R549 第四章第四分册 （19.2.6）至（19.2.9）横截正则性与拟截面

单排用 `python review/editions/build.py r549`。[对照记录和数学复核](R549.md)。

## R550 第四章第二分册 （7.8.1）至（7.8.3）卓越环

单排用 `python review/editions/build.py r550`。[对照记录和数学复核](R550.md)。

## R551 第四章第一分册正文（1.2.5）至（1.2.9）拟分离性判据

单排用 `python review/editions/build.py r551`。[对照记录和数学复核](R551.md)。

## R552 第四章第三分册10.8 修正深度

单排用 `python review/editions/build.py r552`。[对照记录和数学复核](R552.md)。

## R553 第四章第四分册 （19.3.1）至（19.3.4）完全交环与纤维积

单排用 `python review/editions/build.py r553`。[对照记录和数学复核](R553.md)。

## R554 第四章第二分册 （7.8.4）至（7.8.6）卓越环附注和卓越预概形

单排用 `python review/editions/build.py r554`。[对照记录和数学复核](R554.md)。

## R555 第四章第一分册正文（1.3.1）至（1.3.11）局部有限型态射

单排用 `python review/editions/build.py r555`。[对照记录和数学复核](R555.md)。

## R556 第四章第三分册10.9 极大谱与超预概形

单排用 `python review/editions/build.py r556`。[对照记录和数学复核](R556.md)。

## R557 第四章第四分册 （19.3.5）至（19.3.10）相对完全交的判据与复合

单排用 `python review/editions/build.py r557`。[对照记录和数学复核](R557.md)。

## R558 第四章第二分册 （7.9.1）至（7.9.6）消解态射与形式纤维

单排用 `python review/editions/build.py r558`。[对照记录和数学复核](R558.md)。

## R559 第四章第一分册正文（1.4.1）至（1.4.3.1）局部有限表示态射

单排用 `python review/editions/build.py r559`。[对照记录和数学复核](R559.md)。

## R560 第四章第三分册10.10 塞尔的代数空间

单排用 `python review/editions/build.py r560`。[对照记录和数学复核](R560.md)。

## R561 第四章第四分册 （19.4.1）至（19.4.5）爆破的例外除子与正则性

单排用 `python review/editions/build.py r561`。[对照记录和数学复核](R561.md)。

## R562 第四章第二分册 （7.9.7）至（7.9.10）及“待续”

单排用 `python review/editions/build.py r562`。[对照记录和数学复核](R562.md)。

## R563 第四章第一分册正文（1.4.4）至（1.4.7.1）有限表示判据

单排用 `python review/editions/build.py r563`。[对照记录和数学复核](R563.md)。

## R564 第四章第三分册`11 引言及 11.1 平坦点集（诺特情形）

单排用 `python review/editions/build.py r564`。[对照记录和数学复核](R564.md)。

## R565 第四章第四分册 （19.4.6）至（19.4.8）爆破的平坦性与光滑性

单排用 `python review/editions/build.py r565`。[对照记录和数学复核](R565.md)。

## R566 第四章第二分册 书目续表及记号索引

单排用 `python review/editions/build.py r566`。[对照记录和数学复核](R566.md)。

## R567 第四章第一分册正文（1.5.1）至（1.6.5）有限型与有限表示态射

单排用 `python review/editions/build.py r567`。[对照记录和数学复核](R567.md)。

## R568 第四章第三分册11.2 射影极限与平坦性（基变换引理）

单排用 `python review/editions/build.py r568`。[对照记录和数学复核](R568.md)。

## R569 第四章第四分册 （19.4.9）至（19.4.11）爆破的光滑邻域与射影丛中的方程

单排用 `python review/editions/build.py r569`。[对照记录和数学复核](R569.md)。

## R570 第四章第二分册 术语索引

单排用 `python review/editions/build.py r570`。[对照记录和数学复核](R570.md)。

## R571 第四章第一分册正文（1.7.1）至（1.7.9）第一章结论的推广

单排用 `python review/editions/build.py r571`。[对照记录和数学复核](R571.md)。

## R572 第四章第三分册11.2 射影极限与平坦性（有限表示）

单排用 `python review/editions/build.py r572`。[对照记录和数学复核](R572.md)。

## R573 第四章第四分册 19.5 的引言及（19.5.1）至（19.5.3）正则序列的判据

单排用 `python review/editions/build.py r573`。[对照记录和数学复核](R573.md)。

## R574 第四章第二分册 原目录及分册覆盖核查

单排用 `python review/editions/build.py r574`。[对照记录和数学复核](R574.md)。

## R575 第四章第一分册正文（1.7.10）至（1.7.22）第二章与第三章结论的推广

单排用 `python review/editions/build.py r575`。[对照记录和数学复核](R575.md)。

## R576 第四章第三分册11.2 雷诺定理及证明第一至四步

单排用 `python review/editions/build.py r576`。[对照记录和数学复核](R576.md)。

## R577 第四章第四分册 （19.5.4）至（19.5.6）滤过模及德利涅的证明

单排用 `python review/editions/build.py r577`。[对照记录和数学复核](R577.md)。

## R578 第五章预备笔记函数的奇异与超奇异零点

单排用 `python review/editions/build.py r578`。[对照记录和数学复核](R578.md)。

## R579 第四章第一分册正文（1.8.1）至（1.8.5.1）Chevalley 定理

单排用 `python review/editions/build.py r579`。[对照记录和数学复核](R579.md)。

## R580 第四章第三分册11.2 雷诺定理第五、六步及逐点问题

单排用 `python review/editions/build.py r580`。[对照记录和数学复核](R580.md)。

## R581 第四章第四分册 19.6 相对于滤过商模的正则序列

单排用 `python review/editions/build.py r581`。[对照记录和数学复核](R581.md)。

## R582 第五章预备笔记超奇异零点与分歧

单排用 `python review/editions/build.py r582`。[对照记录和数学复核](R582.md)。

## R583 第四章第一分册正文（1.8.6）至（1.8.7.1）泛纤维与根式态射

单排用 `python review/editions/build.py r583`。[对照记录和数学复核](R583.md)。

## R584 第四章第三分册11.3 消去诺特性假设及法向平坦性

单排用 `python review/editions/build.py r584`。[对照记录和数学复核](R584.md)。

## R585 第四章第四分册 19.7 广中的法向平坦判据及第一次局部化

单排用 `python review/editions/build.py r585`。[对照记录和数学复核](R585.md)。

## R586 第五章预备笔记孤立奇点与行列式

单排用 `python review/editions/build.py r586`。[对照记录和数学复核](R586.md)。

## R587 第四章第一分册正文（1.9.1）至（1.9.3.2）归纳极限与可构造集的交

单排用 `python review/editions/build.py r587`。[对照记录和数学复核](R587.md)。

## R588 第四章第三分册11.3 正则序列、单射与余核平坦性

单排用 `python review/editions/build.py r588`。[对照记录和数学复核](R588.md)。

## R589 第四章第四分册 19.7 广中判据的三重归纳与第一种情形

单排用 `python review/editions/build.py r589`。[对照记录和数学复核](R589.md)。

## R590 第五章预备笔记增广与二次奇点

单排用 `python review/editions/build.py r590`。[对照记录和数学复核](R590.md)。

## R591 第四章第一分册正文（1.9.4）至（1.9.9）pro-可构造集与 ind-可构造集

单排用 `python review/editions/build.py r591`。[对照记录和数学复核](R591.md)。

## R592 第四章第三分册11.3 逐纤维平坦性判据与第一 Tor

单排用 `python review/editions/build.py r592`。[对照记录和数学复核](R592.md)。

## R593 第四章第四分册 19.7 广中判据第二种情形、推广问题及三条推论

单排用 `python review/editions/build.py r593`。[对照记录和数学复核](R593.md)。

## R594 第五章预备笔记多方程的超奇异零点

单排用 `python review/editions/build.py r594`。[对照记录和数学复核](R594.md)。

## R595 第四章第一分册正文（1.9.10）至（1.9.16）可构造拓扑

单排用 `python review/editions/build.py r595`。[对照记录和数学复核](R595.md)。

## R596 第四章第三分册11.3 约化、正规、单支性与有限表示的下降

单排用 `python review/editions/build.py r596`。[对照记录和数学复核](R596.md)。

## R597 第四章第四分册 19.8 过渡到射影极限的性质

单排用 `python review/editions/build.py r597`。[对照记录和数学复核](R597.md)。

## R598 第五章预备笔记光滑型与相切点的次数

单排用 `python review/editions/build.py r598`。[对照记录和数学复核](R598.md)。

## R599 第四章第一分册正文（1.10.1）至（1.10.4）对开态射的应用

单排用 `python review/editions/build.py r599`。[对照记录和数学复核](R599.md)。

## R600 第四章第三分册11.4 阿廷底上的平坦性下降与最小理想

单排用 `python review/editions/build.py r600`。[对照记录和数学复核](R600.md)。

## R601 第四章第四分册 19.9 正则序列及沿闭集的纤维深度

单排用 `python review/editions/build.py r601`。[对照记录和数学复核](R601.md)。

## R602 第五章预备笔记初等增广与奇点

单排用 `python review/editions/build.py r602`。[对照记录和数学复核](R602.md)。

## R603 第四章第一分册参考文献续表与记号索引

单排用 `python review/editions/build.py r603`。[对照记录和数学复核](R603.md)。

## R604 第四章第三分册11.4 符号幂及阿廷底上的逐点下降

单排用 `python review/editions/build.py r604`。[对照记录和数学复核](R604.md)。

## R605 第四章第四分册 19.9 纤维深度与闭集补上的上同调

单排用 `python review/editions/build.py r605`。[对照记录和数学复核](R605.md)。

## R606 第五章预备笔记初等奇点的几何变式

单排用 `python review/editions/build.py r606`。[对照记录和数学复核](R606.md)。

## R607 第四章第一分册原术语索引 104 行中法对照

单排用 `python review/editions/build.py r607`。[对照记录和数学复核](R607.md)。

## R608 第四章第三分册11.5 一般下降判据、完备化与固有态射

单排用 `python review/editions/build.py r608`。[对照记录和数学复核](R608.md)。

## R609 第四章第四分册 清单三 B 第 30 至 32 项与拟仿射自态射

单排用 `python review/editions/build.py r609`。[对照记录和数学复核](R609.md)。

## R610 第五章预备笔记光滑二次型与修正判别式

单排用 `python review/editions/build.py r610`。[对照记录和数学复核](R610.md)。

## R611 第四章第一分册原目录与全册页次复核

单排用 `python review/editions/build.py r611`。[对照记录和数学复核](R611.md)。

## R612 第四章第三分册11.5 整扩张与纤维上平坦性的下降

单排用 `python review/editions/build.py r612`。[对照记录和数学复核](R612.md)。

## R613 第五章预备笔记　除子族的固定点与转置

单排用 `python review/editions/build.py r613`。[对照记录和数学复核](R613.md)。

## R614 第五章预备笔记光滑二次型的同构函子

单排用 `python review/editions/build.py r614`。[对照记录和数学复核](R614.md)。

## R615 第五章预备笔记的两种英译题名、法稿拟目与提要

单排用 `python review/editions/build.py r615`。[对照记录和数学复核](R615.md)。

## R616 第四章第三分册11.6 单支底上的平坦性下降

单排用 `python review/editions/build.py r616`。[对照记录和数学复核](R616.md)。

## R617 第五章预备笔记　广义固定点与概形稠密性

单排用 `python review/editions/build.py r617`。[对照记录和数学复核](R617.md)。

## R618 第五章预备笔记轨道态射的忠实平坦性

单排用 `python review/editions/build.py r618`。[对照记录和数学复核](R618.md)。

## R619 超平面、关联概形与相对除子函子

单排用 `python review/editions/build.py r619`。[对照记录和数学复核](R619.md)。

## R620 第四章第三分册11.7 平坦性下降的五个反例

单排用 `python review/editions/build.py r620`。[对照记录和数学复核](R620.md)。

## R621 第五章预备笔记　除子线性系、次数和关联除子

单排用 `python review/editions/build.py r621`。[对照记录和数学复核](R621.md)。

## R622 第五章预备笔记正交群与主齐性纤维丛

单排用 `python review/editions/build.py r622`。[对照记录和数学复核](R622.md)。

## R623 泛超平面截面的不可约性、维数与相伴素循环

单排用 `python review/editions/build.py r623`。[对照记录和数学复核](R623.md)。

## R624 第四章第三分册11.8 平坦性的一个赋值判据

单排用 `python review/editions/build.py r624`。[对照记录和数学复核](R624.md)。

## R625 第五章预备笔记　无固定分支线性系的唯一性和深度引理

单排用 `python review/editions/build.py r625`。[对照记录和数学复核](R625.md)。

## R626 第五章预备笔记正交群的光滑性与局部等平凡性

单排用 `python review/editions/build.py r626`。[对照记录和数学复核](R626.md)。

## R627 泛超平面截面的局部性质与光滑性

单排用 `python review/editions/build.py r627`。[对照记录和数学复核](R627.md)。

## R628 第四章第三分册11.9.1 至 11.9.6 模层同态的分离族与换底

单排用 `python review/editions/build.py r628`。[对照记录和数学复核](R628.md)。

## R629 第五章预备笔记　线性系的非退化条件和延拓判据

单排用 `python review/editions/build.py r629`。[对照记录和数学复核](R629.md)。

## R630 第五章预备笔记射影丛上的可逆层与分解的唯一性

单排用 `python review/editions/build.py r630`。[对照记录和数学复核](R630.md)。

## R631 几何性质、纯不可分重数及特征零的适用范围

单排用 `python review/editions/build.py r631`。[对照记录和数学复核](R631.md)。

## R632 第四章第三分册11.9.7 至 11.9.11 分离族的平坦换底与一个反例

单排用 `python review/editions/build.py r632`。[对照记录和数学复核](R632.md)。

## R633 第五章预备笔记　可逆模与有效除子的延拓

单排用 `python review/editions/build.py r633`。[对照记录和数学复核](R633.md)。

## R634 第五章预备笔记射影丛上可逆模的存在性与度数

单排用 `python review/editions/build.py r634`。[对照记录和数学复核](R634.md)。

## R635 泛超平面截面的几何不可约性与几何连通性

单排用 `python review/editions/build.py r635`。[对照记录和数学复核](R635.md)。

## R636 第四章第三分册11.9.12 至 11.9.15 普遍分离族与幂零加厚

单排用 `python review/editions/build.py r636`。[对照记录和数学复核](R636.md)。

## R637 第五章预备笔记　除子线性系与可逆模

单排用 `python review/editions/build.py r637`。[对照记录和数学复核](R637.md)。

## R638 第五章预备笔记射影丛的态射、同构与射影群

单排用 `python review/editions/build.py r638`。[对照记录和数学复核](R638.md)。

## R639 V-H 变动的超平面截面与“充分一般”的截面

单排用 `python review/editions/build.py r639`。[对照记录和数学复核](R639.md)。

## R640 第四章第三分册11.9.16 至 11.9.18 分离性的纤维判据与普遍单射

单排用 `python review/editions/build.py r640`。[对照记录和数学复核](R640.md)。

## R641 第五章预备笔记　与给定可逆模相伴的除子线性系

单排用 `python review/editions/build.py r641`。[对照记录和数学复核](R641.md)。

## R642 第五章预备笔记射影丛上的有效相对除子

单排用 `python review/editions/build.py r642`。[对照记录和数学复核](R642.md)。

## R643 V-H 连通性判据、（4.4）的作者订正与 Seidenberg 型定理开头

单排用 `python review/editions/build.py r643`。[对照记录和数学复核](R643.md)。

## R644 第四章第三分册11.10 在概形意义下支配的态射族和在概形意义下稠密的子预概形族

单排用 `python review/editions/build.py r644`。[对照记录和数学复核](R644.md)。

## R645 第五章预备笔记　格拉斯曼概形与完全线性系的手批

单排用 `python review/editions/build.py r645`。[对照记录和数学复核](R645.md)。

## R646 第五章预备笔记多重射影丛上的多次数与有效相对除子

单排用 `python review/editions/build.py r646`。[对照记录和数学复核](R646.md)。

## R647 V-H 截面正则性和参数的开集

单排用 `python review/editions/build.py r647`。[对照记录和数学复核](R647.md)。

## R648 第四章第三分册12.0 与 12.1.1 开头 纤维的局部性质与零茎问题

单排用 `python review/editions/build.py r648`。[对照记录和数学复核](R648.md)。

## R649 第五章预备笔记　相伴素循环上的诱导除子

单排用 `python review/editions/build.py r649`。[对照记录和数学复核](R649.md)。

## R650 第五章预备笔记固定可逆模所对应的有效相对除子函子

单排用 `python review/editions/build.py r650`。[对照记录和数学复核](R650.md)。

## R651 V-H Seidenberg 型定理、截面模的支集与几何逐点整

单排用 `python review/editions/build.py r651`。[对照记录和数学复核](R651.md)。

## R652 第四章第三分册12.1.1.1 至 12.1.1.3 一般化与纤维的局部性质

单排用 `python review/editions/build.py r652`。[对照记录和数学复核](R652.md)。

## R653 第五章预备笔记　射影标架与线性系的自同构

单排用 `python review/editions/build.py r653`。[对照记录和数学复核](R653.md)。

## R654 第四章第三分册（15.1.1）至（15.1.4）纤维重数与正则性假设

单排用 `python review/editions/build.py r654`。[对照记录和数学复核](R654.md)。

## R655 V-H 任意超平面截面的连通性

单排用 `python review/editions/build.py r655`。[对照记录和数学复核](R655.md)。

## R656 第四章第三分册12.1.1.4 至 12.1.1.5 纤维相伴素循环的特化

单排用 `python review/editions/build.py r656`。[对照记录和数学复核](R656.md)。

## R657 第五章预备笔记　任意底上的单态射判据

单排用 `python review/editions/build.py r657`。[对照记录和数学复核](R657.md)。

## R658 第四章第三分册（15.2.1）至（15.2.4）普遍开态射的平坦性

单排用 `python review/editions/build.py r658`。[对照记录和数学复核](R658.md)。

## R659 V-H 指定类型的超平面截面或多截面

单排用 `python review/editions/build.py r659`。[对照记录和数学复核](R659.md)。

## R660 第四章第三分册12.1.2 平坦态射在不可约分支上的限制

单排用 `python review/editions/build.py r660`。[对照记录和数学复核](R660.md)。

## R661 第五章预备笔记　除子族及态射函子的切空间

单排用 `python review/editions/build.py r661`。[对照记录和数学复核](R661.md)。

## R662 第四章第三分册（15.3.1）至（15.3.4）约化性与不可约性判据

单排用 `python review/editions/build.py r662`。[对照记录和数学复核](R662.md)。

## R663 V-H 关于（4.2）、（4.3）的补记及（7.2）、（7.3）

单排用 `python review/editions/build.py r663`。[对照记录和数学复核](R663.md)。

## R664 第四章第三分册12.1.3 至 12.1.6 修正深度与纤维上的塞尔条件

单排用 `python review/editions/build.py r664`。[对照记录和数学复核](R664.md)。

## R665 第五章预备笔记　参数射影丛的唯一性与下降

单排用 `python review/editions/build.py r665`。[对照记录和数学复核](R665.md)。

## R666 第四章第三分册（15.4.1）至（15.4.3）Cohen–Macaulay 态射的补充

单排用 `python review/editions/build.py r666`。[对照记录和数学复核](R666.md)。

## R667 V-H 有限平展多截面与射影性

单排用 `python review/editions/build.py r667`。[对照记录和数学复核](R667.md)。

## R668 第四章第三分册12.1.7 与 12.1.8 态射性质成立的开集及两个退化例

单排用 `python review/editions/build.py r668`。[对照记录和数学复核](R668.md)。

## R669 第五章预备笔记　除子集合与线性系的等价关系

单排用 `python review/editions/build.py r669`。[对照记录和数学复核](R669.md)。

## R670 第四章第三分册（15.5.1）至（15.5.2.2）拟有限态射的可分秩

单排用 `python review/editions/build.py r670`。[对照记录和数学复核](R670.md)。

## R671 V-H 例外超平面集合的维数（8.1）、（8.2）

单排用 `python review/editions/build.py r671`。[对照记录和数学复核](R671.md)。

## R672 第四章第三分册12.2 固有态射的纤维及定理 12.2.1

单排用 `python review/editions/build.py r672`。[对照记录和数学复核](R672.md)。

## R673 第五章预备笔记　从除子集合恢复截面空间

单排用 `python review/editions/build.py r673`。[对照记录和数学复核](R673.md)。

## R674 第四章第三分册（15.5.3）至（15.5.5）固有态射纤维的几何连通分支数

单排用 `python review/editions/build.py r674`。[对照记录和数学复核](R674.md)。

## R675 V-H 塞尔条件与过定点的超平面（8.3）

单排用 `python review/editions/build.py r675`。[对照记录和数学复核](R675.md)。

## R676 第四章第三分册12.2.1.1 至 12.2.1.4 分支维数与纤维的总重数

单排用 `python review/editions/build.py r676`。[对照记录和数学复核](R676.md)。

## R677 第五章预备笔记　致迪厄多内的信与深度条件

单排用 `python review/editions/build.py r677`。[对照记录和数学复核](R677.md)。

## R678 第四章第三分册（15.5.6）、（15.5.6.1）泛纤维连通性与拓扑引理

单排用 `python review/editions/build.py r678`。[对照记录和数学复核](R678.md)。

## R679 V-H 截面中余维的下降（8.4）与（8.4.1）

单排用 `python review/editions/build.py r679`。[对照记录和数学复核](R679.md)。

## R680 第四章第三分册12.2.2 至 12.2.3 第二项 纤维上的半连续性与退化例

单排用 `python review/editions/build.py r680`。[对照记录和数学复核](R680.md)。

## R681 第五章预备笔记　手写提纲与倒向笔记

单排用 `python review/editions/build.py r681`。[对照记录和数学复核](R681.md)。

## R682 第四章第三分册（15.5.7）至（15.5.10）几何约化纤维处的常值性与诺特模型

单排用 `python review/editions/build.py r682`。[对照记录和数学复核](R682.md)。

## R683 V-H 塞尔条件的原阶保持判据（8.5）、（8.6）

单排用 `python review/editions/build.py r683`。[对照记录和数学复核](R683.md)。

## R684 第四章第三分册12.2.3 第三至五项 嵌入相伴素循环与固有性

单排用 `python review/editions/build.py r684`。[对照记录和数学复核](R684.md)。

## R685 第五章预备笔记　超平面截面拟目与编写说明的异扫

单排用 `python review/editions/build.py r685`。[对照记录和数学复核](R685.md)。

## R686 第四章第三分册（15.6.1）至（15.6.3）沿截面的分支维数和普遍开性

单排用 `python review/editions/build.py r686`。[对照记录和数学复核](R686.md)。

## R687 V-H 余法模、奇异零点和正合列图

单排用 `python review/editions/build.py r687`。[对照记录和数学复核](R687.md)。

## R688 第四章第三分册12.2.3 第六项 满支集、普遍开性与总重数

单排用 `python review/editions/build.py r688`。[对照记录和数学复核](R688.md)。

## R689 第四章第三分册　雷诺逐点问题中的局部单射

单排用 `python review/editions/build.py r689`。[对照记录和数学复核](R689.md)。

## R690 第四章第三分册（15.6.4）、（15.6.5）含截面值的连通分支之并何时开

单排用 `python review/editions/build.py r690`。[对照记录和数学复核](R690.md)。

## R691 V-H 奇异零点的像、分歧与切映射（8.7）

单排用 `python review/editions/build.py r691`。[对照记录和数学复核](R691.md)。

## R692 第四章第三分册12.2.4 几何连通分支数与纤维的整体函数

单排用 `python review/editions/build.py r692`。[对照记录和数学复核](R692.md)。

## R693 第四章第三分册　相伴分次的逐点平坦性

单排用 `python review/editions/build.py r693`。[对照记录和数学复核](R693.md)。

## R694 第四章第三分册（15.6.6）所选分支的维数、平坦性及约化点集

单排用 `python review/editions/build.py r694`。[对照记录和数学复核](R694.md)。

## R695 V-H 泛平展、双有理与光滑点开集（8.8–8.9）

单排用 `python review/editions/build.py r695`。[对照记录和数学复核](R695.md)。

## R696 第四章第三分册12.3.1 与 12.3.2 逐纤维射影性与射影维数

单排用 `python review/editions/build.py r696`。[对照记录和数学复核](R696.md)。

## R697 第四章第四分册　广中判据中理想分离性的底环

单排用 `python review/editions/build.py r697`。[对照记录和数学复核](R697.md)。

## R698 第四章第三分册（15.6.7）至（15.6.9）几何整分支的开性、固有性与维数

单排用 `python review/editions/build.py r698`。[对照记录和数学复核](R698.md)。

## R699 V-H 双切线、特征零与正特征的例子（8.10–8.12）

单排用 `python review/editions/build.py r699`。[对照记录和数学复核](R699.md)。

## R700 第四章第三分册12.3.3 纤维同调的消失与诺特逼近

单排用 `python review/editions/build.py r700`。[对照记录和数学复核](R700.md)。

## R701 第四章第二分册　两种凝聚性判据的反例

单排用 `python review/editions/build.py r701`。[对照记录和数学复核](R701.md)。

## R702 第四章第三分册（15.6.10）分支维数的例子与群预概形

单排用 `python review/editions/build.py r702`。[对照记录和数学复核](R702.md)。

## R703 V-H 几何正则条件与例外超平面（8.13）

单排用 `python review/editions/build.py r703`。[对照记录和数学复核](R703.md)。

## R704 第四章第三分册12.3.3.1 至 12.3.3.4 模一个正则元的正合性与同调的完备化

单排用 `python review/editions/build.py r704`。[对照记录和数学复核](R704.md)。

## R705 第五章预备笔记　第 25 号档案补回定理（8.7，c）、证明、图及推论（8.8）首段

单排用 `python review/editions/build.py r705`。[对照记录和数学复核](R705.md)。

## R706 第四章第三分册（15.7.1）至（15.7.3）局部固有性的赋值判据

单排用 `python review/editions/build.py r706`。[对照记录和数学复核](R706.md)。

## R707 V-H 可分与几何正规截面的判据、追记（8.14–8.15）

单排用 `python review/editions/build.py r707`。[对照记录和数学复核](R707.md)。

## R708 第四章第三分册12.3.3.5 与 12.3.4 幂零理想与层 Ext、Tor 的消失

单排用 `python review/editions/build.py r708`。[对照记录和数学复核](R708.md)。

## R709 第四章第四分册　不能从完备化下降的二次平展覆盖

单排用 `python review/editions/build.py r709`。[对照记录和数学复核](R709.md)。

## R710 第四章第三分册（15.7.4）、（15.7.5）闭包与态射的局部固有性

单排用 `python review/editions/build.py r710`。[对照记录和数学复核](R710.md)。

## R711 V-H 固有情形、二次曲面与切参数（8.16–8.17）

单排用 `python review/editions/build.py r711`。[对照记录和数学复核](R711.md)。

## R712 第四章第三分册第 13 节导言及 13.1.1、13.1.2 纤维分支的维数下界

单排用 `python review/editions/build.py r712`。[对照记录和数学复核](R712.md)。

## R713 第四章第四分册　正则换底与平展覆盖的下降

单排用 `python review/editions/build.py r713`。[对照记录和数学复核](R713.md)。

## R714 第四章第三分册（15.7.6）至（15.7.8）像上固有、完备离散赋值环与商拓扑

单排用 `python review/editions/build.py r714`。[对照记录和数学复核](R714.md)。

## R715 V-H 截面的不可约性、正规化及余维一分支（8.18）

单排用 `python review/editions/build.py r715`。[对照记录和数学复核](R715.md)。

## R716 第四章第三分册13.1.3 谢瓦莱半连续性定理

单排用 `python review/editions/build.py r716`。[对照记录和数学复核](R716.md)。

## R717 第五章预备笔记　两种馆藏本的题名、拟目及提要

单排用 `python review/editions/build.py r717`。[对照记录和数学复核](R717.md)。

## R718 第四章第三分册（15.7.9）至（15.7.10）普遍拓扑商与所选连通分支的固有性

单排用 `python review/editions/build.py r718`。[对照记录和数学复核](R718.md)。

## R719 V-H 第 8 目末的线性系、中心投影及固定分支

单排用 `python review/editions/build.py r719`。[对照记录和数学复核](R719.md)。

## R720 第四章第三分册13.1.4 至 13.1.7 孤立点与纤维维数的上界

单排用 `python review/editions/build.py r720`。[对照记录和数学复核](R720.md)。

## R721 第五章预备笔记　超平面、关联概形与有限型所指的底

单排用 `python review/editions/build.py r721`。[对照记录和数学复核](R721.md)。

## R722 第四章第三分册（15.7.11）及其引理，纤维固有的开集与拓扑商的下降

单排用 `python review/editions/build.py r722`。[对照记录和数学复核](R722.md)。

## R723 V-H 更换射影浸入及相切点的剩余域（9.1–9.2）

单排用 `python review/editions/build.py r723`。[对照记录和数学复核](R723.md)。

## R724 第四章第三分册13.2.1 至 13.2.3 局部等维支配态射与维数公式

单排用 `python review/editions/build.py r724`。[对照记录和数学复核](R724.md)。

## R725 第五章预备笔记　泛超平面截面的分支、维数和相伴点

单排用 `python review/editions/build.py r725`。[对照记录和数学复核](R725.md)。

## R726 第四章第三分册原印第 249 至 250 页参考书目续篇和记号索引

单排用 `python review/editions/build.py r726`。[对照记录和数学复核](R726.md)。

## R727 V-H 过点与相切截面的几何不可约性（9.3）

单排用 `python review/editions/build.py r727`。[对照记录和数学复核](R727.md)。

## R728 第四章第三分册13.2.4 至 13.2.6 局部环与纤维维数不等式的比较

单排用 `python review/editions/build.py r728`。[对照记录和数学复核](R728.md)。

## R729 第五章预备笔记　泛截面的局部性质与光滑性

单排用 `python review/editions/build.py r729`。[对照记录和数学复核](R729.md)。

## R730 第四章第三分册原印第 251 页术语索引与次页空白面

单排用 `python review/editions/build.py r730`。[对照记录和数学复核](R730.md)。

## R731 V-H （9.4–5）残文、独立推论与超平面截面束（10.1）

单排用 `python review/editions/build.py r731`。[对照记录和数学复核](R731.md)。

## R732 第四章第三分册13.2.7 与 13.2.8 维数不等式取等的分支判据

单排用 `python review/editions/build.py r732`。[对照记录和数学复核](R732.md)。

## R733 第五章预备笔记　几何性质的边批和重数比较

单排用 `python review/editions/build.py r733`。[对照记录和数学复核](R733.md)。

## R734 第四章第三分册原印第 253 至 254 页原目录首两面

单排用 `python review/editions/build.py r734`。[对照记录和数学复核](R734.md)。

## R735 V-H 截面束与爆破（10.2）、几何奇点的有理性

单排用 `python review/editions/build.py r735`。[对照记录和数学复核](R735.md)。

## R736 第四章第三分册13.2.9 在纤维分支的泛点检验维数等式

单排用 `python review/editions/build.py r736`。[对照记录和数学复核](R736.md)。

## R737 第五章预备笔记　泛超平面截面的函数域、准素性和连通性

单排用 `python review/editions/build.py r737`。[对照记录和数学复核](R737.md)。

## R738 第四章第三分册原印第 255 页原目录末面与收稿日期

单排用 `python review/editions/build.py r738`。[对照记录和数学复核](R738.md)。

## R739 V-H 划销的（10.3）与曲线上的二次分歧（10.4）

单排用 `python review/editions/build.py r739`。[对照记录和数学复核](R739.md)。

## R740 第四章第三分册13.2.10 至 13.2.12 纤维各不可约分支的维数集

单排用 `python review/editions/build.py r740`。[对照记录和数学复核](R740.md)。

## R741 第五章预备笔记　变动超平面截面的有理参数和泛点

单排用 `python review/editions/build.py r741`。[对照记录和数学复核](R741.md)。

## R742 第五章《奇异集与超奇异集》补稿第 1、2 页

单排用 `python review/editions/build.py r742`。[对照记录和数学复核](R742.md)。

## R743 V-H Grassmann 概形、Plücker 闭浸入与标准开集

单排用 `python review/editions/build.py r743`。[对照记录和数学复核](R743.md)。

## R744 第四章第三分册13.3.1 局部等维态射的前三个条件

单排用 `python review/editions/build.py r744`。[对照记录和数学复核](R744.md)。

## R745 第五章预备笔记　拟有限条件、作者边注及截面参数的开性

单排用 `python review/editions/build.py r745`。[对照记录和数学复核](R745.md)。

## R746 第五章《奇异集与超奇异集》补稿第 3 页至第 5 页倒数第二段

单排用 `python review/editions/build.py r746`。[对照记录和数学复核](R746.md)。

## R747 V-H 线性子簇、极性与射影次数判据

单排用 `python review/editions/build.py r747`。[对照记录和数学复核](R747.md)。

## R748 第四章第三分册13.3.1.1 指定纤维上的有限态射

单排用 `python review/editions/build.py r748`。[对照记录和数学复核](R748.md)。

## R749 第五章预备笔记　截面的对偶、坏参数集的余维和平坦性

单排用 `python review/editions/build.py r749`。[对照记录和数学复核](R749.md)。

## R750 第五章《奇异集与超奇异集》补稿末三页的逆像与横截性

单排用 `python review/editions/build.py r750`。[对照记录和数学复核](R750.md)。

## R751 V-H 线性截面的记号、关联图和两个投影

单排用 `python review/editions/build.py r751`。[对照记录和数学复核](R751.md)。

## R752 第四章第三分册13.3.1 条件 b）和底的两个条件

单排用 `python review/editions/build.py r752`。[对照记录和数学复核](R752.md)。

## R753 第五章预备笔记　第 5 目的旧表与 Seidenberg 定理

单排用 `python review/editions/build.py r753`。[对照记录和数学复核](R753.md)。

## R754 第五章二次型附录　齐性空间态射的边批与卷末校字

单排用 `python review/editions/build.py r754`。[对照记录和数学复核](R754.md)。

## R755 V-H 泛线性截面的局部性质与几何性质

单排用 `python review/editions/build.py r755`。[对照记录和数学复核](R755.md)。

## R756 第四章第三分册13.3.2–3 等维点、开性及分支判据

单排用 `python review/editions/build.py r756`。[对照记录和数学复核](R756.md)。

## R757 第五章预备笔记　固定超平面截面的分支像与连通性

单排用 `python review/editions/build.py r757`。[对照记录和数学复核](R757.md)。

## R758 第五章二次型附录　奇秩标准型与修正判别式

单排用 `python review/editions/build.py r758`。[对照记录和数学复核](R758.md)。

## R759 V-H 几何不可约性、连通性及其维数条件

单排用 `python review/editions/build.py r759`。[对照记录和数学复核](R759.md)。

## R760 第四章第三分册13.3.4–6 各分支的维数公式和局部等维判据

单排用 `python review/editions/build.py r760`。[对照记录和数学复核](R760.md)。

## R761 第五章预备笔记　第 7 目的改题与有限平展覆盖所需的次数

单排用 `python review/editions/build.py r761`。[对照记录和数学复核](R761.md)。

## R762 第五章光滑型与初等奇点　改题、勘误和两行退文

单排用 `python review/editions/build.py r762`。[对照记录和数学复核](R762.md)。

## R763 V-H 向量丛截面的正则性与 Seidenberg 型结论

单排用 `python review/editions/build.py r763`。[对照记录和数学复核](R763.md)。

## R764 第四章第三分册13.3.7–8 纤维余维数及平坦换底

单排用 `python review/editions/build.py r764`。[对照记录和数学复核](R764.md)。

## R765 第五章预备笔记　（7.2）、（7.3）及划销段的初值

单排用 `python review/editions/build.py r765`。[对照记录和数学复核](R765.md)。

## R766 第五章奇异零点篇　命题五边批及两幅微分图

单排用 `python review/editions/build.py r766`。[对照记录和数学复核](R766.md)。

## R767 V-H 任意线性截面的连通性、多截面及超额维数

单排用 `python review/editions/build.py r767`。[对照记录和数学复核](R767.md)。

## R768 第四章第三分册13.3.9 换底后局部等维性失效的两个例子

单排用 `python review/editions/build.py r768`。[对照记录和数学复核](R768.md)。

## R769 第五章预备笔记　（7.4）的严格不等号与（7.5）的页脚

单排用 `python review/editions/build.py r769`。[对照记录和数学复核](R769.md)。

## R770 第五章奇异零点篇　增广、秩条件与补稿勘误

单排用 `python review/editions/build.py r770`。[对照记录和数学复核](R770.md)。

## R771 V-H 任意余维的截面与塞尔条件

单排用 `python review/editions/build.py r771`。[对照记录和数学复核](R771.md)。

## R772 第四章第三分册第 14 节导言 普遍开态射及其纤维

单排用 `python review/editions/build.py r772`。[对照记录和数学复核](R772.md)。

## R773 第五章预备笔记　例外超平面的余维与有限域上的线性束

单排用 `python review/editions/build.py r773`。[对照记录和数学复核](R773.md)。

## R774 第五章射影丛篇　提要、手改标题与次数

单排用 `python review/editions/build.py r774`。[对照记录和数学复核](R774.md)。

## R775 V-H 奇异零点与交维数过滤

单排用 `python review/editions/build.py r775`。[对照记录和数学复核](R775.md)。

## R776 第四章第三分册14.1.1–2 一点处的开性及邻域基

单排用 `python review/editions/build.py r776`。[对照记录和数学复核](R776.md)。

## R777 第五章预备笔记　塞尔条件及第一例中删去的“正规”

单排用 `python review/editions/build.py r777`。[对照记录和数学复核](R777.md)。

## R778 第五章射影丛篇　逆像公式、同构与射影群边批

单排用 `python review/editions/build.py r778`。[对照记录和数学复核](R778.md)。

## R779 V-H 分歧、切像与任意余维下的对偶性

单排用 `python review/editions/build.py r779`。[对照记录和数学复核](R779.md)。

## R780 第四章第三分册14.1.3 开性点集与局部可构造性

单排用 `python review/editions/build.py r780`。[对照记录和数学复核](R780.md)。

## R781 第五章预备笔记　（8.4）的分支判据和例外集的闭包

单排用 `python review/editions/build.py r781`。[对照记录和数学复核](R781.md)。

## R782 第五章射影丛篇　多次数和有效相对除子的可表性

单排用 `python review/editions/build.py r782`。[对照记录和数学复核](R782.md)。

## R783 V-H 固定中心的截面族与第 12 目末

单排用 `python review/editions/build.py r783`。[对照记录和数学复核](R783.md)。

## R784 第四章第三分册14.1.4–6 一条纤维上的开性与一般化点的提升

单排用 `python review/editions/build.py r784`。[对照记录和数学复核](R784.md)。

## R785 第五章预备笔记　余深度判据与像为闭点的点

单排用 `python review/editions/build.py r785`。[对照记录和数学复核](R785.md)。

## R786 第五章射影丛篇　固定点、转置与无固定分支的线性系

单排用 `python review/editions/build.py r786`。[对照记录和数学复核](R786.md)。

## R787 V-H 初等态射、归纳与正规射影模型

单排用 `python review/editions/build.py r787`。[对照记录和数学复核](R787.md)。

## R788 第四章第三分册14.2.1–2 开态射与维数公式

单排用 `python review/editions/build.py r788`。[对照记录和数学复核](R788.md)。

## R789 第五章预备笔记　余法模和切空间的相对解释

单排用 `python review/editions/build.py r789`。[对照记录和数学复核](R789.md)。

## R790 第五章射影丛篇　伪态射的非退化条件与除子延拓

单排用 `python review/editions/build.py r790`。[对照记录和数学复核](R790.md)。

## R791 V-H 引理 13.3 与初等态射的构造

单排用 `python review/editions/build.py r791`。[对照记录和数学复核](R791.md)。

## R792 第四章第三分册14.2.3–5 纤维分支的维数与局部常性

单排用 `python review/editions/build.py r792`。[对照记录和数学复核](R792.md)。

## R793 第五章预备笔记　奇异零点概形的两种描述与正合列图

单排用 `python review/editions/build.py r793`。[对照记录和数学复核](R793.md)。

## R794 第五章射影丛篇　商层的截面与完全线性系

单排用 `python review/editions/build.py r794`。[对照记录和数学复核](R794.md)。

## R795 V-H 引理 13.3 的证明及经过指定点的截面

单排用 `python review/editions/build.py r795`。[对照记录和数学复核](R795.md)。

## R796 第四章第三分册14.2.6–7 缩小纤维的开邻域

单排用 `python review/editions/build.py r796`。[对照记录和数学复核](R796.md)。

## R797 第五章预备笔记　奇异参数的余维与（8.7）前后的改笔

单排用 `python review/editions/build.py r797`。[对照记录和数学复核](R797.md)。

## R798 第五章射影丛篇　射影标架与无穷小判据

单排用 `python review/editions/build.py r798`。[对照记录和数学复核](R798.md)。

## R799 V-H 注 13.4　有限点集和有限域上的初等邻域

单排用 `python review/editions/build.py r799`。[对照记录和数学复核](R799.md)。

## R800 第四章第三分册14.3.1–3 普遍开态射及其逐点定义

单排用 `python review/editions/build.py r800`。[对照记录和数学复核](R800.md)。

## R801 第五章预备笔记　注（13.4，d）的参数开集与归纳

单排用 `python review/editions/build.py r801`。[对照记录和数学复核](R801.md)。

## R802 第五章奇异零点篇　两种英本及判别式的扭曲

单排用 `python review/editions/build.py r802`。[对照记录和数学复核](R802.md)。

## R803 V-H 锥投影的构造与关联族

单排用 `python review/editions/build.py r803`。[对照记录和数学复核](R803.md)。

## R804 第四章第三分册14.3.3.1–4 逐点普遍开性的检验与运算

单排用 `python review/editions/build.py r804`。[对照记录和数学复核](R804.md)。

## R805 第五章预备笔记　注（13.4，d）在没有严格一般化点时的补证

单排用 `python review/editions/build.py r805`。[对照记录和数学复核](R805.md)。

## R806 第五章奇异零点篇　增广与初等奇点的几个判据

单排用 `python review/editions/build.py r806`。[对照记录和数学复核](R806.md)。

## R807 V-H 泛锥投影的纤维与相对 Cohen–Macaulay 性

单排用 `python review/editions/build.py r807`。[对照记录和数学复核](R807.md)。

## R808 第四章第三分册14.3.5–7 局部有限闭覆盖与离散赋值环判据

单排用 `python review/editions/build.py r808`。[对照记录和数学复核](R808.md)。

## R809 第五章预备笔记　注（13.4，d）的五次超曲面反例

单排用 `python review/editions/build.py r809`。[对照记录和数学复核](R809.md)。

## R810 第五章二次型篇　修正判别式与非约化底

单排用 `python review/editions/build.py r810`。[对照记录和数学复核](R810.md)。

## R811 V-H （14.4）至（14.6）及第 14 目末

单排用 `python review/editions/build.py r811`。[对照记录和数学复核](R811.md)。

## R812 第四章第三分册14.3.8–9 正则曲线上的判据与普遍开点集

单排用 `python review/editions/build.py r812`。[对照记录和数学复核](R812.md)。

## R813 第五章预备笔记　注（13.4，d）的避开条件与三次曲线族

单排用 `python review/editions/build.py r813`。[对照记录和数学复核](R813.md)。

## R814 第五章线性系篇　射影丛与相对除子

单排用 `python review/editions/build.py r814`。[对照记录和数学复核](R814.md)。

## R815 V-H 第 15 目开头、非空公理与维数公式

单排用 `python review/editions/build.py r815`。[对照记录和数学复核](R815.md)。

## R816 第四章第三分册14.3.10–12 赋值环上的纤维维数与阿廷的命题

单排用 `python review/editions/build.py r816`。[对照记录和数学复核](R816.md)。

## R817 第四章第一分册　形式光滑代数的逐次平坦提升

单排用 `python review/editions/build.py r817`。[对照记录和数学复核](R817.md)。

## R818 第五章线性系篇　伪态射、参数与除子集合

单排用 `python review/editions/build.py r818`。[对照记录和数学复核](R818.md)。

## R819 V-H 第 15 目末段、横截判据与全篇核查

单排用 `python review/editions/build.py r819`。[对照记录和数学复核](R819.md)。

## R820 第四章第三分册14.3.13–14 极大点处的纤维维数与开性

单排用 `python review/editions/build.py r820`。[对照记录和数学复核](R820.md)。

## R821 第四章第一分册　可数生成及另外两种情形的平坦提升

单排用 `python review/editions/build.py r821`。[对照记录和数学复核](R821.md)。

## R822 第五章预备笔记　非超平面各篇的原页与译页总核

单排用 `python review/editions/build.py r822`。[对照记录和数学复核](R822.md)。

## R823 V-H （13.4）和（14.1）的行端、移入符与引用

单排用 `python review/editions/build.py r823`。[对照记录和数学复核](R823.md)。

## R824 第四章第三分册14.4.1 普遍开态射的谢瓦莱判据

单排用 `python review/editions/build.py r824`。[对照记录和数学复核](R824.md)。

## R825 第四章第一分册　正则性判据与一维商环的提升

单排用 `python review/editions/build.py r825`。[对照记录和数学复核](R825.md)。

## R826 第二卷第 1 节的带号式、交换图与原目录

单排用 `python review/editions/build.py r826`。[对照记录和数学复核](R826.md)。

## R827 V-H （8.8）至（8.10）的手写补句及英稿异文

单排用 `python review/editions/build.py r827`。[对照记录和数学复核](R827.md)。

## R828 第四章第三分册14.4.1.1–2 几何单支点与整扩张的局部谱

单排用 `python review/editions/build.py r828`。[对照记录和数学复核](R828.md)。

## R829 第四章第一分册　一般底上的平坦提升反例

单排用 `python review/editions/build.py r829`。[对照记录和数学复核](R829.md)。

## R830 第二卷第 2.1 至 2.6 小节的带号式、交换图与原目录

单排用 `python review/editions/build.py r830`。[对照记录和数学复核](R830.md)。

## R831 V-H （8.10）至（8.13）的直纹定义和页顶证明

单排用 `python review/editions/build.py r831`。[对照记录和数学复核](R831.md)。

## R832 第四章第三分册14.4.1.3 局部拟有限态射的开性与判据的证明

单排用 `python review/editions/build.py r832`。[对照记录和数学复核](R832.md)。

## R833 第四章第一分册　扉页、提要与组合维数

单排用 `python review/editions/build.py r833`。[对照记录和数学复核](R833.md)。

## R834 第二卷第 2.7 至 2.9 小节的带号式、交换图与原目录

单排用 `python review/editions/build.py r834`。[对照记录和数学复核](R834.md)。

## R835 V-H （8.14）至（8.18）的余维界与跨页手稿

单排用 `python review/editions/build.py r835`。[对照记录和数学复核](R835.md)。

## R836 第四章第三分册14.4.2–3 纤维上的普遍开性与维数比较

单排用 `python review/editions/build.py r836`。[对照记录和数学复核](R836.md)。

## R837 第四章第一分册　局部余维数和分支公式

单排用 `python review/editions/build.py r837`。[对照记录和数学复核](R837.md)。

## R838 第二卷第 3 节的带号式、交换图与原目录

单排用 `python review/editions/build.py r838`。[对照记录和数学复核](R838.md)。

## R839 V-H （8.18）续至（9.5）的页缘补文与奇点唯一性

单排用 `python review/editions/build.py r839`。[对照记录和数学复核](R839.md)。

## R840 第四章第三分册14.4.4–5 谢瓦莱判据及其邻域形式

单排用 `python review/editions/build.py r840`。[对照记录和数学复核](R840.md)。

## R841 第四章第一分册　链条件、双等维和最小反例

单排用 `python review/editions/build.py r841`。[对照记录和数学复核](R841.md)。

## R842 第二卷第 4 节的带号式、交换图与原目录

单排用 `python review/editions/build.py r842`。[对照记录和数学复核](R842.md)。

## R843 V-H 超平面截面束、爆破与划销的（10.3）

单排用 `python review/editions/build.py r843`。[对照记录和数学复核](R843.md)。

## R844 第四章第三分册14.4.6–7 局部环的等维性与纤维维数公式

单排用 `python review/editions/build.py r844`。[对照记录和数学复核](R844.md)。

## R845 第四章第一分册　正则、拟正则与分离性的准确用处

单排用 `python review/editions/build.py r845`。[对照记录和数学复核](R845.md)。

## R846 第二卷第 5 节的带号式、交换图与原目录

单排用 `python review/editions/build.py r846`。[对照记录和数学复核](R846.md)。

## R847 V-H Grassmann 概形的包含判据与英译打字稿末页

单排用 `python review/editions/build.py r847`。[对照记录和数学复核](R847.md)。

## R848 第四章第三分册14.4.8–9 有限换底、正规化与普遍开性的下降

单排用 `python review/editions/build.py r848`。[对照记录和数学复核](R848.md)。

## R849 第四章第一分册　任意换底的正则性与中间商的分离性

单排用 `python review/editions/build.py r849`。[对照记录和数学复核](R849.md)。

## R850 第二卷第 6 节的带号式、交换图与原目录

单排用 `python review/editions/build.py r850`。[对照记录和数学复核](R850.md)。

## R851 V-H 线性截面记号与至 5.7 的推广说明

单排用 `python review/editions/build.py r851`。[对照记录和数学复核](R851.md)。

## R852 第四章第三分册14.4.10 谢瓦莱判据的适用范围与分支上的开性

单排用 `python review/editions/build.py r852`。[对照记录和数学复核](R852.md)。

## R853 第四章第一分册　层上的正则性、共同邻域和凝聚假设

单排用 `python review/editions/build.py r853`。[对照记录和数学复核](R853.md)。

## R854 第二卷第 7 节的带号式、交换图与原目录

单排用 `python review/editions/build.py r854`。[对照记录和数学复核](R854.md)。

## R855 V-H 第 12 目回引（8.2）的旧条件与推广（8.7）的删稿

单排用 `python review/editions/build.py r855`。[对照记录和数学复核](R855.md)。

## R856 第四章第三分册14.5.1–2 普遍开态射与拟截面

单排用 `python review/editions/build.py r856`。[对照记录和数学复核](R856.md)。

## R857 第四章第一分册　环的维数、指定的极大理想与数乘同态环

单排用 `python review/editions/build.py r857`。[对照记录和数学复核](R857.md)。

## R858 第二卷第 8.1 至 8.4 小节的带号式、交换图与原目录

单排用 `python review/editions/build.py r858`。[对照记录和数学复核](R858.md)。

## R859 V-H 固定中心的截面、初等态射和阿廷定理

单排用 `python review/editions/build.py r859`。[对照记录和数学复核](R859.md)。

## R860 第四章第三分册14.5.3–7 拟截面的构造与一维正则底

单排用 `python review/editions/build.py r860`。[对照记录和数学复核](R860.md)。

## R861 第四章第一分册　诺特半局部环、长度多项式及齐次参数

单排用 `python review/editions/build.py r861`。[对照记录和数学复核](R861.md)。

## R862 第二卷第 8.5 至 8.7 小节的带号式、交换图与原目录

单排用 `python review/editions/build.py r862`。[对照记录和数学复核](R862.md)。

## R863 V-H 引理（13.3）的切空间条件与附注（13.4）的移排

单排用 `python review/editions/build.py r863`。[对照记录和数学复核](R863.md)。

## R864 第四章第三分册14.5.8–9 有理点的提升与拟截面判据

单排用 `python review/editions/build.py r864`。[对照记录和数学复核](R864.md)。

## R865 第四章第一分册　诺特局部环的参数系、维数与支集

单排用 `python review/editions/build.py r865`。[对照记录和数学复核](R865.md)。

## R866 第二卷第 8.8 至 8.11 小节的带号式、交换图与原目录

单排用 `python review/editions/build.py r866`。[对照记录和数学复核](R866.md)。

## R867 V-H 锥投影的三个手写记号与关联图

单排用 `python review/editions/build.py r867`。[对照记录和数学复核](R867.md)。

## R868 第四章第三分册14.5.10 有限满射换底后的局部截面（第一至三步）

单排用 `python review/editions/build.py r868`。[对照记录和数学复核](R868.md)。

## R869 第四章第一分册　深度、余深度和极大正则序列

单排用 `python review/editions/build.py r869`。[对照记录和数学复核](R869.md)。

## R870 第二卷第 8.12 至 8.14 小节的带号式、交换图与原目录

单排用 `python review/editions/build.py r870`。[对照记录和数学复核](R870.md)。

## R871 V-H 泛锥投影的纤维及（14.3）所引的附注

单排用 `python review/editions/build.py r871`。[对照记录和数学复核](R871.md)。

## R872 第四章第三分册14.5.10 芒福德命题的双有理归结（第四、五步）

单排用 `python review/editions/build.py r872`。[对照记录和数学复核](R872.md)。

## R873 第四章第一分册　Cohen–Macaulay 模与参数系的各前段

单排用 `python review/editions/build.py r873`。[对照记录和数学复核](R873.md)。

## R874 第二卷书末、清单一的带号式和目录定位

单排用 `python review/editions/build.py r874`。[对照记录和数学复核](R874.md)。

## R875 V-H 锥投影的微分性质及三幅交换图

单排用 `python review/editions/build.py r875`。[对照记录和数学复核](R875.md)。

## R876 第四章第三分册14.5.11 仿射性的下降及引理 14.5.11.1

单排用 `python review/editions/build.py r876`。[对照记录和数学复核](R876.md)。

## R877 第四章第一分册　正则局部环与正则商环

单排用 `python review/editions/build.py r877`。[对照记录和数学复核](R877.md)。

## R878 第二卷原页、带号式、图和索引联检

单排用 `python review/editions/build.py r878`。[对照记录和数学复核](R878.md)。

## R879 V-H 第 15 目退文及可构造而不闭的参数集

单排用 `python review/editions/build.py r879`。[对照记录和数学复核](R879.md)。

## R880 第四章第三分册14.5.12 相对丰沛性的下降及第 14 节末

单排用 `python review/editions/build.py r880`。[对照记录和数学复核](R880.md)。

## R881 第四章第一分册　模的射影维数与内射维数回顾

单排用 `python review/editions/build.py r881`。[对照记录和数学复核](R881.md)。

## R882 第四章第四分册的原页、式号及条号分界

单排用 `python review/editions/build.py r882`。[对照记录和数学复核](R882.md)。

## R883 超平面截面与锥投影的异本页标及合篇校样

单排用 `python review/editions/build.py r883`。[对照记录和数学复核](R883.md)。

## R884 第二章（8.10.7）Grauert 判别准则与正次幂的分裂

单排用 `python review/editions/build.py r884`。[对照记录和数学复核](R884.md)。

## R885 第四章第一分册　正则环的上同调理论

单排用 `python review/editions/build.py r885`。[对照记录和数学复核](R885.md)。

## R886 第四章第四分册扉页、浸入的法向不变量与基本微分不变量

单排用 `python review/editions/build.py r886`。[对照记录和数学复核](R886.md)。

## R887 超平面截面与锥投影的浸入假设及英本异文

单排用 `python review/editions/build.py r887`。[对照记录和数学复核](R887.md)。

## R888 第二章（8.10.7）特征三下余法层的分裂问题

单排用 `python review/editions/build.py r888`。[对照记录和数学复核](R888.md)。

## R889 第四章第一分册　增广环的逆像及其重建

单排用 `python review/editions/build.py r889`。[对照记录和数学复核](R889.md)。

## R890 第四章第四分册微分不变量的函子性及正合列

单排用 `python review/editions/build.py r890`。[对照记录和数学复核](R890.md)。

## R891 从曲线束的二次分歧到 Grassmann 函子

单排用 `python review/editions/build.py r891`。[对照记录和数学复核](R891.md)。

## R892 第四章第三分册（13.3.1）局部等维判据对底的确切要求

单排用 `python review/editions/build.py r892`。[对照记录和数学复核](R892.md)。

## R893 第四章第一分册　以双模为核的环扩张

单排用 `python review/editions/build.py r893`。[对照记录和数学复核](R893.md)。

## R894 第四章第四分册相对切层、外微分和模的主部层

单排用 `python review/editions/build.py r894`。[对照记录和数学复核](R894.md)。

## R895 线性截面的直接选取及页码回引

单排用 `python review/editions/build.py r895`。[对照记录和数学复核](R895.md)。

## R896 第四章第三分册（11.2.10）雷诺定理逐点形式的补证

单排用 `python review/editions/build.py r896`。[对照记录和数学复核](R896.md)。

## R897 第四章第一分册　扩张类的群与无限直和

单排用 `python review/editions/build.py r897`。[对照记录和数学复核](R897.md)。

## R898 第四章第四分册微分算子、正则浸入与微分光滑态射

单排用 `python review/editions/build.py r898`。[对照记录和数学复核](R898.md)。

## R899 线性截面的切像与点的恢复

单排用 `python review/editions/build.py r899`。[对照记录和数学复核](R899.md)。

## R900 形式光滑与相伴分次环中有限表示的译名

单排用 `python review/editions/build.py r900`。[对照记录和数学复核](R900.md)。

## R901 第四章第一分册　代数扩张与对称的二次上同调

单排用 `python review/editions/build.py r901`。[对照记录和数学复核](R901.md)。

## R902 第四章第四分册形式微分性质与光滑、非分歧、平展判据

单排用 `python review/editions/build.py r902`。[对照记录和数学复核](R902.md)。

## R903 附注（8.15）的引文与过指定点的截面

单排用 `python review/editions/build.py r903`。[对照记录和数学复核](R903.md)。

## R904 第一卷原印第 80 至 103 页和原目录的页码定位

单排用 `python review/editions/build.py r904`。[对照记录和数学复核](R904.md)。

## R905 第四章第一分册　拓扑环扩张与连续双模同态

单排用 `python review/editions/build.py r905`。[对照记录和数学复核](R905.md)。

## R906 第四章第四分册光滑性下降、纤维判据、相对维数与子预概形

单排用 `python review/editions/build.py r906`。[对照记录和数学复核](R906.md)。

## R907 V-H　异扫、截面束和锥投影的普遍图

单排用 `python review/editions/build.py r907`。[对照记录和数学复核](R907.md)。

## R908 第一卷原印第 104 至 155 页与第 3 至 7 节目录定位

单排用 `python review/editions/build.py r908`。[对照记录和数学复核](R908.md)。

## R909 第四章第一分册　形式光滑代数与 Cohen 环的引言

单排用 `python review/editions/build.py r909`。[对照记录和数学复核](R909.md)。

## R910 第四章第四分册横截态射、无穷小判据与拟截面

单排用 `python review/editions/build.py r910`。[对照记录和数学复核](R910.md)。

## R911 初等态射、好邻域和曲线的完备化

单排用 `python review/editions/build.py r911`。[对照记录和数学复核](R911.md)。

## R912 第一卷原印第 156 至 169 页及有理函数层公式两版

单排用 `python review/editions/build.py r912`。[对照记录和数学复核](R912.md)。

## R913 第四章第一分册　形式单态射、形式满态射与相容的左逆

单排用 `python review/editions/build.py r913`。[对照记录和数学复核](R913.md)。

## R914 第四章第四分册平展覆盖、迹、有限平展代数和局部结构

单排用 `python review/editions/build.py r914`。[对照记录和数学复核](R914.md)。

## R915 Grassmann 概形的引文、拟紧性及锥投影

单排用 `python review/editions/build.py r915`。[对照记录和数学复核](R915.md)。

## R916 第一卷开集基上的预层、有限覆盖判据及图式和原注核验表

单排用 `python review/editions/build.py r916`。[对照记录和数学复核](R916.md)。

## R917 第四章第一分册　左逆的检验与形式右逆

单排用 `python review/editions/build.py r917`。[对照记录和数学复核](R917.md)。

## R918 第四章第四分册亨泽尔局部环及亨泽尔化

单排用 `python review/editions/build.py r918`。[对照记录和数学复核](R918.md)。

## R919 任意超平面截面的连通性及例外分支

单排用 `python review/editions/build.py r919`。[对照记录和数学复核](R919.md)。

## R920 第三卷两分册题名异文、空白面和原目录定位

单排用 `python review/editions/build.py r920`。[对照记录和数学复核](R920.md)。

## R921 第四章第一分册　形式投射模、分离完备化与扩张标量

单排用 `python review/editions/build.py r921`。[对照记录和数学复核](R921.md)。

## R922 第四章第四分册亨泽尔化与卓越性、严格局部环和形式纤维

单排用 `python review/editions/build.py r922`。[对照记录和数学复核](R922.md)。

## R923 图态射的退文、根式判据及非分歧时的次数

单排用 `python review/editions/build.py r923`。[对照记录和数学复核](R923.md)。

## R924 第三卷第二分册命题（6.2.5）无下界情形的截断比较

单排用 `python review/editions/build.py r924`。[对照记录和数学复核](R924.md)。

## R925 第四章第一分册　形式幂级数与形式光滑代数的乘积

单排用 `python review/editions/build.py r925`。[对照记录和数学复核](R925.md)。

## R926 第四章第四分册几何单支或正规预概形上的平展预概形

单排用 `python review/editions/build.py r926`。[对照记录和数学复核](R926.md)。

## R927 第 9 目的两组退文与一般相切截面的奇点数

单排用 `python review/editions/build.py r927`。[对照记录和数学复核](R927.md)。

## R928 第三卷第一分册射影极限与双函子谱序列的原印记号

单排用 `python review/editions/build.py r928`。[对照记录和数学复核](R928.md)。

## R929 第四章第一分册　形式光滑的连续提升与作者撤销的命题

单排用 `python review/editions/build.py r929`。[对照记录和数学复核](R929.md)。

## R930 第四章第四分册完备诺特局部代数与拟有限态射

单排用 `python review/editions/build.py r930`。[对照记录和数学复核](R930.md)。

## R931 定理（8.7）的原图、行列式的符号与换底

单排用 `python review/editions/build.py r931`。[对照记录和数学复核](R931.md)。

## R932 第三卷两分册原页入口与第二分册第 7.7 小节的跨页范围

单排用 `python review/editions/build.py r932`。[对照记录和数学复核](R932.md)。

## R933 第四章第一分册　形式光滑判据与形式投射性

单排用 `python review/editions/build.py r933`。[对照记录和数学复核](R933.md)。

## R934 第四章第四分册正则浸入、相对完全交和爆破的正则性

单排用 `python review/editions/build.py r934`。[对照记录和数学复核](R934.md)。

## R935 V-H 拟目、说明与各稿目题对照

单排用 `python review/editions/build.py r935`。[对照记录和数学复核](R935.md)。

## R936 第三卷第二分册 Euler–Poincaré 特征数的求和指标与奇次秩公式

单排用 `python review/editions/build.py r936`。[对照记录和数学复核](R936.md)。

## R937 第四章第一分册　相伴分次环与一元截断环的检验

单排用 `python review/editions/build.py r937`。[对照记录和数学复核](R937.md)。

## R938 第四章第四分册模的正则序列及法向平坦判据

单排用 `python review/editions/build.py r938`。[对照记录和数学复核](R938.md)。

## R939 旧命题（4.6）的行间改笔、平坦性与移录

单排用 `python review/editions/build.py r939`。[对照记录和数学复核](R939.md)。

## R940 第三卷第二分册注记（7.7.9）第（iii）项的可表性补证

单排用 `python review/editions/build.py r940`。[对照记录和数学复核](R940.md)。

## R941 第四章第一分册　相伴分次环中的形式投射性与形式双态射

单排用 `python review/editions/build.py r941`。[对照记录和数学复核](R941.md)。

## R942 第四章第四分册正则浸入的极限与深度

单排用 `python review/editions/build.py r942`。[对照记录和数学复核](R942.md)。

## R943 法稿第 27 页的断句与参数开集上的平坦性

单排用 `python review/editions/build.py r943`。[对照记录和数学复核](R943.md)。

## R944 第三卷第一分册上同调、换底及分次模的十四处式号引文

单排用 `python review/editions/build.py r944`。[对照记录和数学复核](R944.md)。

## R945 第四章第一分册　相伴分次环判据逆向的两个假设

单排用 `python review/editions/build.py r945`。[对照记录和数学复核](R945.md)。

## R946 第四章第四分册亚纯函数与伪态射的定义域

单排用 `python review/editions/build.py r946`。[对照记录和数学复核](R946.md)。

## R947 法稿第 29 页的叠字与 Stein 分解的有限因子

单排用 `python review/editions/build.py r947`。[对照记录和数学复核](R947.md)。

## R948 第三卷第二分册的外幂公式与半连续性原注所引书目

单排用 `python review/editions/build.py r948`。[对照记录和数学复核](R948.md)。

## R949 第四章第一分册　域扩张的形式光滑性与系数域

单排用 `python review/editions/build.py r949`。[对照记录和数学复核](R949.md)。

## R950 第四章第四分册伪态射的复合和相对亚纯函数

单排用 `python review/editions/build.py r950`。[对照记录和数学复核](R950.md)。

## R951 第 8 目开头及旧（8.2）中删去的“可构造”

单排用 `python review/editions/build.py r951`。[对照记录和数学复核](R951.md)。

## R952 第三卷第一分册存在性定理中的零化指数和闭浸入

单排用 `python review/editions/build.py r952`。[对照记录和数学复核](R952.md)。

## R953 第四章第一分册　局部同态的形式光滑性与完备张量积

单排用 `python review/editions/build.py r953`。[对照记录和数学复核](R953.md)。

## R954 第四章第四分册除子、可逆分式理想和除子的像

单排用 `python review/editions/build.py r954`。[对照记录和数学复核](R954.md)。

## R955 第 31 页的两道短斜笔与截面间的包含关系

单排用 `python review/editions/build.py r955`。[对照记录和数学复核](R955.md)。

## R956 第三卷两分册所引同调代数和层论文献的缩写

单排用 `python review/editions/build.py r956`。[对照记录和数学复核](R956.md)。

## R957 第四章第一分册　局部提升问题与正则序列的一种构造

单排用 `python review/editions/build.py r957`。[对照记录和数学复核](R957.md)。

## R958 第四章第四分册余维一的正循环、正规化和一维预概形上的除子

单排用 `python review/editions/build.py r958`。[对照记录和数学复核](R958.md)。

## R959 （8.7）的补页原图及（8.8）两项维数的改笔

单排用 `python review/editions/build.py r959`。[对照记录和数学复核](R959.md)。

## R960 第三卷谱序列的退化条件与两项滤过复形

单排用 `python review/editions/build.py r960`。[对照记录和数学复核](R960.md)。

## R961 第四章第一分册　Cohen 代数与完备局部环的结构

单排用 `python review/editions/build.py r961`。[对照记录和数学复核](R961.md)。

## R962 第四章第四分册循环的像和正则局部环的析因性

单排用 `python review/editions/build.py r962`。[对照记录和数学复核](R962.md)。

## R963 （9.3）的退改与（9.5）手写标题下的原字

单排用 `python review/editions/build.py r963`。[对照记录和数学复核](R963.md)。

## R964 第四章第二分册第 2、3 节的原页、公式、图和页下注

单排用 `python review/editions/build.py r964`。[对照记录和数学复核](R964.md)。

## R965 第四章第一分册　相对形式光滑的测试环与提升次数

单排用 `python review/editions/build.py r965`。[对照记录和数学复核](R965.md)。

## R966 第四章第四分册分歧集的纯性及旁析因性

单排用 `python review/editions/build.py r966`。[对照记录和数学复核](R966.md)。

## R967 第 12 节的维数改笔与 Grassmann 概形的非光滑点

单排用 `python review/editions/build.py r967`。[对照记录和数学复核](R967.md)。

## R968 第四章第二分册第 4 节的式号、基域变换图与原注

单排用 `python review/editions/build.py r968`。[对照记录和数学复核](R968.md)。

## R969 第四章第一分册　导子与平方零扩张

单排用 `python review/editions/build.py r969`。[对照记录和数学复核](R969.md)。

## R970 第四章第四分册 Ramanujam 与 Samuel 定理和相对除子

单排用 `python review/editions/build.py r970`。[对照记录和数学复核](R970.md)。

## R971 经指定子空间截取的条件与（13.4）的移排

单排用 `python review/editions/build.py r971`。[对照记录和数学复核](R971.md)。

## R972 第四章第二分册第 5 节的原页、维数公式与纯性判据

单排用 `python review/editions/build.py r972`。[对照记录和数学复核](R972.md)。

## R973 第四章第一分册　导子的函子性质和两条正合列的右端

单排用 `python review/editions/build.py r973`。[对照记录和数学复核](R973.md)。

## R974 第四章第四分册参考书目、记号索引、术语索引与原目录

单排用 `python review/editions/build.py r974`。[对照记录和数学复核](R974.md)。

## R975 第 15 目的两幅交换图、三行退文和拟有限条件

单排用 `python review/editions/build.py r975`。[对照记录和数学复核](R975.md)。

## R976 第四章第二分册第 6 节的平坦性公式、正规化与几何单支

单排用 `python review/editions/build.py r976`。[对照记录和数学复核](R976.md)。

## R977 第四章第一分册　连续导子与离散商的归纳极限

单排用 `python review/editions/build.py r977`。[对照记录和数学复核](R977.md)。

## R978 第四章第四分册勘误与增补清单三 A 部及 B 部第 1 至 19 项

单排用 `python review/editions/build.py r978`。[对照记录和数学复核](R978.md)。

## R979 第 1 目的配对式与泛截面的概形结构

单排用 `python review/editions/build.py r979`。[对照记录和数学复核](R979.md)。

## R980 第四章第二分册第 7 节的形式纤维、卓越环及几何正则点集

单排用 `python review/editions/build.py r980`。[对照记录和数学复核](R980.md)。

## R981 第四章第一分册　主部、微分和平方零环的微分模

单排用 `python review/editions/build.py r981`。[对照记录和数学复核](R981.md)。

## R982 第四章第四分册勘误与增补清单三 B 部第 20 至 31 项

单排用 `python review/editions/build.py r982`。[对照记录和数学复核](R982.md)。

## R983 （2.8）至（2.18）的退文和泛截面的光滑性

单排用 `python review/editions/build.py r983`。[对照记录和数学复核](R983.md)。

## R984 第四章第二分册的原目录、记号与术语索引、续书目和原页定位

单排用 `python review/editions/build.py r984`。[对照记录和数学复核](R984.md)。

## R985 第四章第一分册　微分模的函子性质与换底方块

单排用 `python review/editions/build.py r985`。[对照记录和数学复核](R985.md)。

## R986 第四章第四分册勘误与增补清单三 B 部第 32 至 53 项及卷末印记

单排用 `python review/editions/build.py r986`。[对照记录和数学复核](R986.md)。

## R987 第 3 目的旧推论、分支链和（4.2）的两条删项

单排用 `python review/editions/build.py r987`。[对照记录和数学复核](R987.md)。

## R988 第四章第三分册拟截面的选取、原页回引与全册核验表

单排用 `python review/editions/build.py r988`。[对照记录和数学复核](R988.md)。

## R989 第四章第一分册　微分模的正合列与相对形式光滑

单排用 `python review/editions/build.py r989`。[对照记录和数学复核](R989.md)。

## R990 第四章第四分册原页、图式、索引与清单三联检

单排用 `python review/editions/build.py r990`。[对照记录和数学复核](R990.md)。

## R991 （4.4）的退字、（5.3）的平坦点与（5.6）的旧表

单排用 `python review/editions/build.py r991`。[对照记录和数学复核](R991.md)。

## R992 第二卷分次模的有限性、扭转的换底与原页核对

单排用 `python review/editions/build.py r992`。[对照记录和数学复核](R992.md)。

## R993 第四章第一分册　商代数的微分与平方零扩张的截面

单排用 `python review/editions/build.py r993`。[对照记录和数学复核](R993.md)。

## R994 第五章扭子用语与法稿改笔

单排用 `python review/editions/build.py r994`。[对照记录和数学复核](R994.md)。

## R995 （6.1）末行原有限制及（7.1）指定剩余次数的选点

单排用 `python review/editions/build.py r995`。[对照记录和数学复核](R995.md)。

## R996 第二卷四处印字的辨读与同书互证

单排用 `python review/editions/build.py r996`。[对照记录和数学复核](R996.md)。

## R997 第四章第一分册　非完美性模和扩张的特征同态

单排用 `python review/editions/build.py r997`。[对照记录和数学复核](R997.md)。

## R998 第四章（11.3.12）平坦性判据的另一证明

单排用 `python review/editions/build.py r998`。[对照记录和数学复核](R998.md)。

## R999 （8.4）删行下标、（8.5）的两道边注及例外集

单排用 `python review/editions/build.py r999`。[对照记录和数学复核](R999.md)。

## R1000 第一卷形式预概形上定义理想的存在性

单排用 `python review/editions/build.py r1000`。[对照记录和数学复核](R1000.md)。

## R1001 第四章第一分册　特征同态、传递列和中间域

单排用 `python review/editions/build.py r1001`。[对照记录和数学复核](R1001.md)。

## R1002 第四章（8.13.6）的两个群概形猜想

单排用 `python review/editions/build.py r1002`。[对照记录和数学复核](R1002.md)。

## R1003 余法模图中的分解与奇异零点

单排用 `python review/editions/build.py r1003`。[对照记录和数学复核](R1003.md)。

## R1004 第三卷逐项凝聚复形的完备化比较

单排用 `python review/editions/build.py r1004`。[对照记录和数学复核](R1004.md)。

## R1005 第四章第一分册　非完美性模的换底和商环的特征同态

单排用 `python review/editions/build.py r1005`。[对照记录和数学复核](R1005.md)。

## R1006 第四章（8.14.3）比较映射单射和满射的分别判据

单排用 `python review/editions/build.py r1006`。[对照记录和数学复核](R1006.md)。

## R1007 （8.10）至（8.13）的直纹条件与实际切参数

单排用 `python review/editions/build.py r1007`。[对照记录和数学复核](R1007.md)。

## R1008 第三卷幂零加厚的代数化

单排用 `python review/editions/build.py r1008`。[对照记录和数学复核](R1008.md)。

## R1009 第四章第一分册　拓扑环的微分模与形式平展性

单排用 `python review/editions/build.py r1009`。[对照记录和数学复核](R1009.md)。

## R1010 第四章（9.4.9）任意纤维上逐茎挠与无挠的可构造性

单排用 `python review/editions/build.py r1010`。[对照记录和数学复核](R1010.md)。

## R1011 （8.14）至（8.18）的删行与线性系的几何分支数

单排用 `python review/editions/build.py r1011`。[对照记录和数学复核](R1011.md)。

## R1012 第二卷 Grauert 判别准则中形式分裂条件的省略

单排用 `python review/editions/build.py r1012`。[对照记录和数学复核](R1012.md)。

## R1013 第四章第一分册　拓扑特征同态的严格性判据与完备化

单排用 `python review/editions/build.py r1013`。[对照记录和数学复核](R1013.md)。

## R1014 第四章（11.9.8）整环之间的自由换底反例

单排用 `python review/editions/build.py r1014`。[对照记录和数学复核](R1014.md)。

## R1015 线性束、爆破及几何二重点的定义域

单排用 `python review/editions/build.py r1015`。[对照记录和数学复核](R1015.md)。

## R1016 第一卷有限覆盖上定义理想的构造

单排用 `python review/editions/build.py r1016`。[对照记录和数学复核](R1016.md)。

## R1017 第四章第一分册　幂级数的微分和完备化后的正合性

单排用 `python review/editions/build.py r1017`。[对照记录和数学复核](R1017.md)。

## R1018 第四章（11.9.11）任意平坦换底下分离性的逐点判据

单排用 `python review/editions/build.py r1018`。[对照记录和数学复核](R1018.md)。

## R1019 Grassmann 概形、线性子簇与极性

单排用 `python review/editions/build.py r1019`。[对照记录和数学复核](R1019.md)。

## R1020 第三卷秩不等式的两个检验模

单排用 `python review/editions/build.py r1020`。[对照记录和数学复核](R1020.md)。

## R1021 第四章第一分册　连续左逆与相对形式光滑性

单排用 `python review/editions/build.py r1021`。[对照记录和数学复核](R1021.md)。

## R1022 第四章（11.9.8）至（11.9.11）中保持所有分离族的诺特底环

单排用 `python review/editions/build.py r1022`。[对照记录和数学复核](R1022.md)。

## R1023 线性截面与关联预概形

单排用 `python review/editions/build.py r1023`。[对照记录和数学复核](R1023.md)。

## R1024 第二卷去顶点锥上同构的延拓

单排用 `python review/editions/build.py r1024`。[对照记录和数学复核](R1024.md)。

## R1025 第四章第一分册　余法同态的稠密像与第 21 节引言

单排用 `python review/editions/build.py r1025`。[对照记录和数学复核](R1025.md)。

## R1026 第四章（12.2.3，vi）取结构层时的普遍开反例

单排用 `python review/editions/build.py r1026`。[对照记录和数学复核](R1026.md)。

## R1027 分歧、切像和固定中心的线性截面族

单排用 `python review/editions/build.py r1027`。[对照记录和数学复核](R1027.md)。

## R1028 第二卷无穷远处的限制与一次可逆元

单排用 `python review/editions/build.py r1028`。[对照记录和数学复核](R1028.md)。

## R1029 第四章第一分册　特征、标量扩张和有限代数的纤维

单排用 `python review/editions/build.py r1029`。[对照记录和数学复核](R1029.md)。

## R1030 第四章（12.2.3，vi）模去一个元素所失的一维分支

单排用 `python review/editions/build.py r1030`。[对照记录和数学复核](R1030.md)。

## R1031 初等态射与阿廷邻域的边界次数

单排用 `python review/editions/build.py r1031`。[对照记录和数学复核](R1031.md)。

## R1032 第一卷有理函数层的拉回

单排用 `python review/editions/build.py r1032`。[对照记录和数学复核](R1032.md)。

## R1033 第四章第一分册　由微分判别生成性及两组元素的并

单排用 `python review/editions/build.py r1033`。[对照记录和数学复核](R1033.md)。

## R1034 第四章（15.2.2.1）任意赋值环上的平坦性引理

单排用 `python review/editions/build.py r1034`。[对照记录和数学复核](R1034.md)。

## R1035 锥投影的函子像与去心投影的截面

单排用 `python review/editions/build.py r1035`。[对照记录和数学复核](R1035.md)。

## R1036 致迪厄多内的信、拟目次序与删段的深度条件

单排用 `python review/editions/build.py r1036`。[对照记录和数学复核](R1036.md)。

## R1037 第四章第一分册　截面的存在、导子与分裂正合列

单排用 `python review/editions/build.py r1037`。[对照记录和数学复核](R1037.md)。

## R1038 第四章（11.8.1）与（15.2.2）任意约化底上的赋值判据

单排用 `python review/editions/build.py r1038`。[对照记录和数学复核](R1038.md)。

## R1039 锥投影的纤维维数上界与相对平坦性

单排用 `python review/editions/build.py r1039`。[对照记录和数学复核](R1039.md)。

## R1040 射影丛篇的次数、底模和开闭分割

单排用 `python review/editions/build.py r1040`。[对照记录和数学复核](R1040.md)。

## R1041 第四章第一分册　相对 Frobenius 同态与指定像的提升

单排用 `python review/editions/build.py r1041`。[对照记录和数学复核](R1041.md)。

## R1042 第四章（12.2.3，vi）几何约化纤维模的肯定情形

单排用 `python review/editions/build.py r1042`。[对照记录和数学复核](R1042.md)。

## R1043 锥投影的分歧纤维和几何切空间

单排用 `python review/editions/build.py r1043`。[对照记录和数学复核](R1043.md)。

## R1044 射影标架引理的指标、删句和逆转置

单排用 `python review/editions/build.py r1044`。[对照记录和数学复核](R1044.md)。

## R1045 第四章第一分册　非完美性模与平坦性

单排用 `python review/editions/build.py r1045`。[对照记录和数学复核](R1045.md)。

## R1046 第四章（15.1.4，ii）二维正规底上的普通长度反例

单排用 `python review/editions/build.py r1046`。[对照记录和数学复核](R1046.md)。

## R1047 蒙彼利埃两份馆方题页的六条脚注与三份英译题名

单排用 `python review/editions/build.py r1047`。[对照记录和数学复核](R1047.md)。

## R1048 推论（3.5）的两次留空和关联可逆模的旧论证

单排用 `python review/editions/build.py r1048`。[对照记录和数学复核](R1048.md)。

## R1049 第四章第一分册　非完美性模的基与换底

单排用 `python review/editions/build.py r1049`。[对照记录和数学复核](R1049.md)。

## R1050 第四章（15.3.4，ii）有限自由且源约化的多分支反例

单排用 `python review/editions/build.py r1050`。[对照记录和数学复核](R1050.md)。

## R1051 补页两端的接文、截面的字母与有限平展开集

单排用 `python review/editions/build.py r1051`。[对照记录和数学复核](R1051.md)。

## R1052 关联除子的逆像与延拓

单排用 `python review/editions/build.py r1052`。[对照记录和数学复核](R1052.md)。

## R1053 第四章第一分册　中间域的微分模和域扩张的 p-基

单排用 `python review/editions/build.py r1053`。[对照记录和数学复核](R1053.md)。

## R1054 第四章（10.4.14，ii）正则概形上满的根式双有理自态射

单排用 `python review/editions/build.py r1054`。[对照记录和数学复核](R1054.md)。

## R1055 英译打字稿末页、秩可变的商与线性子簇的包含

单排用 `python review/editions/build.py r1055`。[对照记录和数学复核](R1055.md)。

## R1056 满同态的商层与完全线性系的旁记

单排用 `python review/editions/build.py r1056`。[对照记录和数学复核](R1056.md)。

## R1057 第四章第一分册　MacLane 判据的五个条件

单排用 `python review/editions/build.py r1057`。[对照记录和数学复核](R1057.md)。

## R1058 第四章（13.2.9）维数不等式两端之差

单排用 `python review/editions/build.py r1058`。[对照记录和数学复核](R1058.md)。

## R1059 公理化的开头与末页，过两点的截面及几何不可约性

单排用 `python review/editions/build.py r1059`。[对照记录和数学复核](R1059.md)。

## R1060 除子线性系的退字与有限维条件

单排用 `python review/editions/build.py r1060`。[对照记录和数学复核](R1060.md)。

## R1061 第四章第一分册　代表元域及 Cohen 环的局部提升

单排用 `python review/editions/build.py r1061`。[对照记录和数学复核](R1061.md)。

## R1062 第四章（13.2.10）逆命题与正规化上闭点的高度

单排用 `python review/editions/build.py r1062`。[对照记录和数学复核](R1062.md)。

## R1063 从（2.7）到第 11 目的接页复查及正则性、深度与余法丛记号

单排用 `python review/editions/build.py r1063`。[对照记录和数学复核](R1063.md)。

## R1064 奇异零点笔记的行列式符号与判别式截面

单排用 `python review/editions/build.py r1064`。[对照记录和数学复核](R1064.md)。

## R1065 第四章第一分册　可容许性缺陷及其加法公式

单排用 `python review/editions/build.py r1065`。[对照记录和数学复核](R1065.md)。

## R1066 第四章（13.3.3）经过指定点的分支与邻近的分支

单排用 `python review/editions/build.py r1066`。[对照记录和数学复核](R1066.md)。

## R1067 第 11 至第 14 目接页与五种底本的整页复查表

单排用 `python review/editions/build.py r1067`。[对照记录和数学复核](R1067.md)。

## R1068 奇异零点的二次关系和对光滑环境的独立性

单排用 `python review/editions/build.py r1068`。[对照记录和数学复核](R1068.md)。

## R1069 第四章第一分册　Cartier 等式与可容许域的最小次数

单排用 `python review/editions/build.py r1069`。[对照记录和数学复核](R1069.md)。

## R1070 第四章（9.8.9.1）同时准素骨架中的标记与长度

单排用 `python review/editions/build.py r1070`。[对照记录和数学复核](R1070.md)。

## R1071 说明中拟移的（10.3）、同态的退字与爆破的概形论像

单排用 `python review/editions/build.py r1071`。[对照记录和数学复核](R1071.md)。

## R1072 正则增广、二次关系和推论十的局部推广

单排用 `python review/editions/build.py r1072`。[对照记录和数学复核](R1072.md)。

## R1073 第四章第一分册　可容许性判据与向下滤过的假设

单排用 `python review/editions/build.py r1073`。[对照记录和数学复核](R1073.md)。

## R1074 第四章（14.5.7）正则曲线的浸入与正规分支的反例

单排用 `python review/editions/build.py r1074`。[对照记录和数学复核](R1074.md)。

## R1075 （5.1）的删括语、（5.2）的两处域记号和一般换底的余核

单排用 `python review/editions/build.py r1075`。[对照记录和数学复核](R1075.md)。

## R1076 光滑型、极超奇异零点与初等增广的手稿异文

单排用 `python review/editions/build.py r1076`。[对照记录和数学复核](R1076.md)。

## R1077 第四章第一分册　可容许域的选择与幂级数分式域的交

单排用 `python review/editions/build.py r1077`。[对照记录和数学复核](R1077.md)。

## R1078 第四章（15.6.4）任意底上的局部有限表示情形

单排用 `python review/editions/build.py r1078`。[对照记录和数学复核](R1078.md)。

## R1079 （7.1）原引的两个条号、划掉的命题号和有限平坦多截面

单排用 `python review/editions/build.py r1079`。[对照记录和数学复核](R1079.md)。

## R1080 初等奇点的退稿、几何变式及剩余域条件

单排用 `python review/editions/build.py r1080`。[对照记录和数学复核](R1080.md)。

## R1081 第四章第一分册　幂级数环的完备微分模与分离条件

单排用 `python review/editions/build.py r1081`。[对照记录和数学复核](R1081.md)。

## R1082 第四章（15.6.6，iii）与（15.6.7）的有限性假设

单排用 `python review/editions/build.py r1082`。[对照记录和数学复核](R1082.md)。

## R1083 （7.3）划销段的断词与（7.4）有限剩余域上的闭浸入

单排用 `python review/editions/build.py r1083`。[对照记录和数学复核](R1083.md)。

## R1084 修正判别式的退字、直和公式及模二计算

单排用 `python review/editions/build.py r1084`。[对照记录和数学复核](R1084.md)。

## R1085 第四章第一分册　形式幂级数的秩差公式与有限性假设

单排用 `python review/editions/build.py r1085`。[对照记录和数学复核](R1085.md)。

## R1086 第四章（15.6.8）与（15.6.9）的局部有限型情形

单排用 `python review/editions/build.py r1086`。[对照记录和数学复核](R1086.md)。

## R1087 （8.2）两个旧条号、余深度公式与框划推论的余维界

单排用 `python review/editions/build.py r1087`。[对照记录和数学复核](R1087.md)。

## R1088 同构空间的退式、结构输运和两种有限条件

单排用 `python review/editions/build.py r1088`。[对照记录和数学复核](R1088.md)。

## R1089 第四章第一分册　常数域的次数与秩差的最小值

单排用 `python review/editions/build.py r1089`。[对照记录和数学复核](R1089.md)。

## R1090 第四章（15.7.5）局部谱与开邻域的固有性判据

单排用 `python review/editions/build.py r1090`。[对照记录和数学复核](R1090.md)。

## R1091 （8.7）退文的末三格及特征二时的分歧结构

单排用 `python review/editions/build.py r1091`。[对照记录和数学复核](R1091.md)。

## R1092 齐性空间边批、两条标准型引理和极化核

单排用 `python review/editions/build.py r1092`。[对照记录和数学复核](R1092.md)。

## R1093 第四章第一分册　秩不等式取等号的子域能否共用

单排用 `python review/editions/build.py r1093`。[对照记录和数学复核](R1093.md)。

## R1094 第四章（15.7.4）闭包的极大点与赋值环判据

单排用 `python review/editions/build.py r1094`。[对照记录和数学复核](R1094.md)。

## R1095 （9.3）的三格退字、叠打比值与基点集上的深度

单排用 `python review/editions/build.py r1095`。[对照记录和数学复核](R1095.md)。

## R1096 16.12 的两次改写与正交群扭子的下降

单排用 `python review/editions/build.py r1096`。[对照记录和数学复核](R1096.md)。

## R1097 第四章第一分册　形式光滑性的提升与截断环的代数结构

单排用 `python review/editions/build.py r1097`。[对照记录和数学复核](R1097.md)。

## R1098 第四章（15.7.6，d）赋值环谱的端点与分离性

单排用 `python review/editions/build.py r1098`。[对照记录和数学复核](R1098.md)。

## R1099 纤维模的删式与塞尔条件的逆向判别

单排用 `python review/editions/build.py r1099`。[对照记录和数学复核](R1099.md)。

## R1100 末两条的退句、局部等平凡性和平方根扭子

单排用 `python review/editions/build.py r1100`。[对照记录和数学复核](R1100.md)。

## R1101 第四章第一分册　阿廷局部环上的提升与长一的核

单排用 `python review/editions/build.py r1101`。[对照记录和数学复核](R1101.md)。

## R1102 第四章（15.7.9）至（15.7.11）的有限型假设

单排用 `python review/editions/build.py r1102`。[对照记录和数学复核](R1102.md)。

## R1103 （13.4）的三格退字及过有限点集的同一条纤维

单排用 `python review/editions/build.py r1103`。[对照记录和数学复核](R1103.md)。

## R1104 两种奇异零点、附注的删段及重数

单排用 `python review/editions/build.py r1104`。[对照记录和数学复核](R1104.md)。

## R1105 第四章第一分册　特征同态的单射性和两种左逆

单排用 `python review/editions/build.py r1105`。[对照记录和数学复核](R1105.md)。

## R1106 第四章（15.7.10）及（15.7.11）商拓扑的换底检验

单排用 `python review/editions/build.py r1106`。[对照记录和数学复核](R1106.md)。

## R1107 第 15 目非空公理的退文、等式末字和光滑参数空间上的跳维

单排用 `python review/editions/build.py r1107`。[对照记录和数学复核](R1107.md)。

## R1108 命题五的第三项、删去的证明和极化行列式

单排用 `python review/editions/build.py r1108`。[对照记录和数学复核](R1108.md)。

## R1109 第四章第一分册　带标记的三元组和实现等价的映射

单排用 `python review/editions/build.py r1109`。[对照记录和数学复核](R1109.md)。

## R1110 第四章（15.5.1，i、ii）的点数与有理性

单排用 `python review/editions/build.py r1110`。[对照记录和数学复核](R1110.md)。

## R1111 局部描述及普遍截面的退行，（2.1）的删注和（2.4）的旧引

单排用 `python review/editions/build.py r1111`。[对照记录和数学复核](R1111.md)。

## R1112 图（D）、第十六节的退文与重合的奇异点

单排用 `python review/editions/build.py r1112`。[对照记录和数学复核](R1112.md)。

## R1113 第四章第一分册　由维数决定的范围和极小维数代表

单排用 `python review/editions/build.py r1113`。[对照记录和数学复核](R1113.md)。

## R1114 第四章（15.5.7）与（15.5.9，ii）泛化等式和邻域常值性

单排用 `python review/editions/build.py r1114`。[对照记录和数学复核](R1114.md)。

## R1115 （2.8）的模名、（2.14）的基域及（2.18）退去的词头

单排用 `python review/editions/build.py r1115`。[对照记录和数学复核](R1115.md)。

## R1116 射影丛篇定理一的秩、分割和典范同态

单排用 `python review/editions/build.py r1116`。[对照记录和数学复核](R1116.md)。

## R1117 第四章第一分册　子域族、平方零扩张与有限秩假设

单排用 `python review/editions/build.py r1117`。[对照记录和数学复核](R1117.md)。

## R1118 第四章（15.5.4）的几何连通分支数与同分支关系

单排用 `python review/editions/build.py r1118`。[对照记录和数学复核](R1118.md)。

## R1119 引理的旧题号、可分性留白与（4.2）的诺特条件退文

单排用 `python review/editions/build.py r1119`。[对照记录和数学复核](R1119.md)。

## R1120 推论一之五、原点以外的同构与分次模

单排用 `python review/editions/build.py r1120`。[对照记录和数学复核](R1120.md)。

## R1121 第四章第一分册　局部化后的完备化及泛纤维

单排用 `python review/editions/build.py r1121`。[对照记录和数学复核](R1121.md)。

## R1122 第四章（15.5.6）的幂等元证明及赋值环的秩

单排用 `python review/editions/build.py r1122`。[对照记录和数学复核](R1122.md)。

## R1123 （4.4）的旧措辞与（5.2）、（5.3）的退式和行间增删

单排用 `python review/editions/build.py r1123`。[对照记录和数学复核](R1123.md)。

## R1124 射影丛之间的态射、整体截面记号与满射条件

单排用 `python review/editions/build.py r1124`。[对照记录和数学复核](R1124.md)。

## R1125 第四章第一分册　常数项与余切空间的秩

单排用 `python review/editions/build.py r1125`。[对照记录和数学复核](R1125.md)。

## R1126 第四章（15.4.3）保持原靶的条件及变元个数

单排用 `python review/editions/build.py r1126`。[对照记录和数学复核](R1126.md)。

## R1127 （5.5）的残句、（5.6）旧表及（6.1）至（7.1）改号

单排用 `python review/editions/build.py r1127`。[对照记录和数学复核](R1127.md)。

## R1128 射影丛的同构、六行旁批与整体线性代表

单排用 `python review/editions/build.py r1128`。[对照记录和数学复核](R1128.md)。

## R1129 第四章第一分册　微分图的中行和张量积后的核

单排用 `python review/editions/build.py r1129`。[对照记录和数学复核](R1129.md)。

## R1130 第四章（15.1.1）普通长度的上界及取等条件

单排用 `python review/editions/build.py r1130`。[对照记录和数学复核](R1130.md)。

## R1131 （8.4）的两重余维界、（8.6）的深度下标和余法丛的退文

单排用 `python review/editions/build.py r1131`。[对照记录和数学复核](R1131.md)。

## R1132 相对除子的次数和普遍除子的方程

单排用 `python review/editions/build.py r1132`。[对照记录和数学复核](R1132.md)。

## R1133 第四章第一分册　平方零商上的特征同态与截面

单排用 `python review/editions/build.py r1133`。[对照记录和数学复核](R1133.md)。

## R1134 第四章（15.5.1，iii）以有限态射判别几何单支性

单排用 `python review/editions/build.py r1134`。[对照记录和数学复核](R1134.md)。

## R1135 对偶超曲面的光滑部分与（8.8）至（8.9）的退改

单排用 `python review/editions/build.py r1135`。[对照记录和数学复核](R1135.md)。

## R1136 多重射影丛的部分次数、因子置换与相对除子

单排用 `python review/editions/build.py r1136`。[对照记录和数学复核](R1136.md)。

## R1137 第四章第一分册　添根前后的余切秩及其差值

单排用 `python review/editions/build.py r1137`。[对照记录和数学复核](R1137.md)。

## R1138 第四章（15.2.4，v）与（15.3.4，ii）逐分支选择赋值环

单排用 `python review/editions/build.py r1138`。[对照记录和数学复核](R1138.md)。

## R1139 （8.10）至（8.12）的双切线、一般线性束与光滑参数判据

单排用 `python review/editions/build.py r1139`。[对照记录和数学复核](R1139.md)。

## R1140 固定可逆模的相对除子及其表示模

单排用 `python review/editions/build.py r1140`。[对照记录和数学复核](R1140.md)。

## R1141 第四章第一分册　何时可以从幂的分解确定导子

单排用 `python review/editions/build.py r1141`。[对照记录和数学复核](R1141.md)。

## R1142 第四章（14.3.9，ii）普遍开点集与底空间的诺特性

单排用 `python review/editions/build.py r1142`。[对照记录和数学复核](R1142.md)。

## R1143 第 9 目相切像的余维、三次的上界和（9.5）的旧题

单排用 `python review/editions/build.py r1143`。[对照记录和数学复核](R1143.md)。

## R1144 除子族、固定点及上插后又退去的参数

单排用 `python review/editions/build.py r1144`。[对照记录和数学复核](R1144.md)。

## R1145 第四章第一分册　有限扩张的余切空间与正则性

单排用 `python review/editions/build.py r1145`。[对照记录和数学复核](R1145.md)。

## R1146 第四章（18.5.16，i）亨泽尔对上有限平展覆盖的提升

单排用 `python review/editions/build.py r1146`。[对照记录和数学复核](R1146.md)。

## R1147 （8.13）几何正则性的退文及余维一例外分支

单排用 `python review/editions/build.py r1147`。[对照记录和数学复核](R1147.md)。

## R1148 广义固定点、投影与闭包

单排用 `python review/editions/build.py r1148`。[对照记录和数学复核](R1148.md)。

## R1149 第四章第一分册　混合特征时怎样直接判别正则性

单排用 `python review/editions/build.py r1149`。[对照记录和数学复核](R1149.md)。

## R1150 第四章（21.12.14，v）分歧集的纯性与平展开集的仿射性

单排用 `python review/editions/build.py r1150`。[对照记录和数学复核](R1150.md)。

## R1151 （8.14）两处“或者”、超奇异点像的旧式及（8.15）的回引

单排用 `python review/editions/build.py r1151`。[对照记录和数学复核](R1151.md)。

## R1152 无固定分支的唯一性及深度引理

单排用 `python review/editions/build.py r1152`。[对照记录和数学复核](R1152.md)。

## R1153 第四章第一分册　有限纯不可分换底的余切空间

单排用 `python review/editions/build.py r1153`。[对照记录和数学复核](R1153.md)。

## R1154 第四章（21.12.14，iv）闭纤维条件不能推出条件（W）

单排用 `python review/editions/build.py r1154`。[对照记录和数学复核](R1154.md)。

## R1155 （8.16）的余维旧数、锥顶截面的收缩与（8.17，c）的两种手记

单排用 `python review/editions/build.py r1155`。[对照记录和数学复核](R1155.md)。

## R1156 非退化条件、局部自由模及直像的换底

单排用 `python review/editions/build.py r1156`。[对照记录和数学复核](R1156.md)。

## R1157 第四章第一分册　几何正则性与有限子扩张的次数

单排用 `python review/editions/build.py r1157`。[对照记录和数学复核](R1157.md)。

## R1158 第四章（7.5.4，i）可分代数扩张之上的有限剩余域扩张

单排用 `python review/editions/build.py r1158`。[对照记录和数学复核](R1158.md)。

## R1159 （8.18）三处维数的改动、旧证覆字与锥面的检验

单排用 `python review/editions/build.py r1159`。[对照记录和数学复核](R1159.md)。

## R1160 局部析因与可逆模的延拓

单排用 `python review/editions/build.py r1160`。[对照记录和数学复核](R1160.md)。

## R1161 第四章第一分册　形式光滑点集何时为开集

单排用 `python review/editions/build.py r1161`。[对照记录和数学复核](R1161.md)。

## R1162 第四章（7.5.4，ii）纤维模的深度、余深度和张量积的诺特性

单排用 `python review/editions/build.py r1162`。[对照记录和数学复核](R1162.md)。

## R1163 线性系末段的旧商式、繁算一词与例外集闭包中的超平面

单排用 `python review/editions/build.py r1163`。[对照记录和数学复核](R1163.md)。

## R1164 除子线性系、可逆模及已删的塞尔条件

单排用 `python review/editions/build.py r1164`。[对照记录和数学复核](R1164.md)。

## R1165 第四章第一分册　雅可比判据中余法模同态的靶

单排用 `python review/editions/build.py r1165`。[对照记录和数学复核](R1165.md)。

## R1166 第四章（7.5.4，i、iv）几何约化、局部整与指定余维内的正则性

单排用 `python review/editions/build.py r1166`。[对照记录和数学复核](R1166.md)。

## R1167 超平面束的例外集、少一点的直线与有限域上的最小扩张次数

单排用 `python review/editions/build.py r1167`。[对照记录和数学复核](R1167.md)。

## R1168 推论 4.2、旧推论 5.3 及完全线性系

单排用 `python review/editions/build.py r1168`。[对照记录和数学复核](R1168.md)。

## R1169 第四章第一分册　局部雅可比判据中的有限生成条件

单排用 `python review/editions/build.py r1169`。[对照记录和数学复核](R1169.md)。

## R1170 第四章（18.5.16，i）亨泽尔对上不能提升的二重平展覆盖

单排用 `python review/editions/build.py r1170`。[对照记录和数学复核](R1170.md)。

## R1171 线性束与爆破的同构、手改的全序及局部诺特时的逆命题

单排用 `python review/editions/build.py r1171`。[对照记录和数学复核](R1171.md)。

## R1172 命题 4.3、射影标架与逆转置

单排用 `python review/editions/build.py r1172`。[对照记录和数学复核](R1172.md)。

## R1173 第四章第一分册　Zariski 判据、正则点集和任意扩域

单排用 `python review/editions/build.py r1173`。[对照记录和数学复核](R1173.md)。

## R1174 第四章（7.5.4，i）、（7.5.8）可分中间域满足有限扩域生成条件时的纤维与完备张量积

单排用 `python review/editions/build.py r1174`。[对照记录和数学复核](R1174.md)。

## R1175 未划去的爆破命题、推论的旧次数与局部闭曲线的几何纤维

单排用 `python review/editions/build.py r1175`。[对照记录和数学复核](R1175.md)。

## R1176 一般底、偏差与函子单态性的检验

单排用 `python review/editions/build.py r1176`。[对照记录和数学复核](R1176.md)。

## R1177 第四章第一分册　不限制域扩张时的形式光滑性

单排用 `python review/editions/build.py r1177`。[对照记录和数学复核](R1177.md)。

## R1178 第四章（7.5.8）可分代数扩张下的完备张量积及仅有可分性时的反例

单排用 `python review/editions/build.py r1178`。[对照记录和数学复核](R1178.md)。

## R1179 第 11 目的副题、外幂及局部截面处的有限性

单排用 `python review/editions/build.py r1179`。[对照记录和数学复核](R1179.md)。

## R1180 线性系的下降、基准除子与等秩检验

单排用 `python review/editions/build.py r1180`。[对照记录和数学复核](R1180.md)。

## R1181 第四章第一分册　Nagata 判据中的余法模、完备微分及参数子环

单排用 `python review/editions/build.py r1181`。[对照记录和数学复核](R1181.md)。

## R1182 第四章（7.5.8）任意第二剩余域下完备张量积约化或为整环的判据

单排用 `python review/editions/build.py r1182`。[对照记录和数学复核](R1182.md)。

## R1183 极性、包含判据与未指定秩的商函子

单排用 `python review/editions/build.py r1183`。[对照记录和数学复核](R1183.md)。

## R1184 致迪厄多内的信、深度不等号与逐点条件的内部

单排用 `python review/editions/build.py r1184`。[对照记录和数学复核](R1184.md)。

## R1185 第四章第一分册　Nagata 判据中导子的系数和最小次数

单排用 `python review/editions/build.py r1185`。[对照记录和数学复核](R1185.md)。

## R1186 第四章（7.5.4，i）开性和正则元提升两条件的反例与沿用传递性时的特征零结论

单排用 `python review/editions/build.py r1186`。[对照记录和数学复核](R1186.md)。

## R1187 线性截面的余维、普遍商和关联浸入

单排用 `python review/editions/build.py r1187`。[对照记录和数学复核](R1187.md)。

## R1188 手写提纲、权重图、卷首异扫及射影丛篇提要

单排用 `python review/editions/build.py r1188`。[对照记录和数学复核](R1188.md)。

## R1189 第四章第一分册　导子的系数子域、开性及原例的级数

单排用 `python review/editions/build.py r1189`。[对照记录和数学复核](R1189.md)。

## R1190 第四章（7.5.4，i）沿用传递性和下降时的等特征结论

单排用 `python review/editions/build.py r1190`。[对照记录和数学复核](R1190.md)。

## R1191 泛线性簇的独立性和点闭包判据

单排用 `python review/editions/build.py r1191`。[对照记录和数学复核](R1191.md)。

## R1192 奇异集补稿所引的秩的变化与微分补遗

单排用 `python review/editions/build.py r1192`。[对照记录和数学复核](R1192.md)。

## R1193 第四章第一分册　日本环、纯不可分扩张和诺特假设

单排用 `python review/editions/build.py r1193`。[对照记录和数学复核](R1193.md)。

## R1194 第四章（7.5.4，i）沿用通约时混合特征下的剩余域充分条件

单排用 `python review/editions/build.py r1194`。[对照记录和数学复核](R1194.md)。

## R1195 截面连通性的指标和维数下界

单排用 `python review/editions/build.py r1195`。[对照记录和数学复核](R1195.md)。

## R1196 超奇异性稿的节号、值域与异本批注

单排用 `python review/editions/build.py r1196`。[对照记录和数学复核](R1196.md)。

## R1197 第四章第一分册　Tate 定理中的主素理想、赋值及有限性

单排用 `python review/editions/build.py r1197`。[对照记录和数学复核](R1197.md)。

## R1198 第四章（7.5.4，i）沿用传递性和下降时混合特征一般情形的补证尝试

单排用 `python review/editions/build.py r1198`。[对照记录和数学复核](R1198.md)。

## R1199 截面的正则性与维数判据

单排用 `python review/editions/build.py r1199`。[对照记录和数学复核](R1199.md)。

## R1200 极化行列式的手注、余法列及分歧子预概形

单排用 `python review/editions/build.py r1200`。[对照记录和数学复核](R1200.md)。

## R1201 第四章第一分册　完备整环的有限扩张与局部性

单排用 `python review/editions/build.py r1201`。[对照记录和数学复核](R1201.md)。

## R1202 第四章（7.5.4，ii）纤维模作用环的逐点诺特性与对角点公式

单排用 `python review/editions/build.py r1202`。[对照记录和数学复核](R1202.md)。

## R1203 （8.2）回引中被截的减一和超额维数

单排用 `python review/editions/build.py r1203`。[对照记录和数学复核](R1203.md)。

## R1204 行列式图、两个理想与交模层

单排用 `python review/editions/build.py r1204`。[对照记录和数学复核](R1204.md)。

## R1205 第四章第一分册　检验全分式环扩域后的约化性

单排用 `python review/editions/build.py r1205`。[对照记录和数学复核](R1205.md)。

## R1206 第四章（7.5.4，ii）纤维模在对角点完备化时的限制

单排用 `python review/editions/build.py r1206`。[对照记录和数学复核](R1206.md)。

## R1207 关于（8.4）至（8.6）的练习与塞尔条件的分界

单排用 `python review/editions/build.py r1207`。[对照记录和数学复核](R1207.md)。

## R1208 可逆模层的微分图和左下角的幂次

单排用 `python review/editions/build.py r1208`。[对照记录和数学复核](R1208.md)。

## R1209 第四章第一分册　单支、几何单支及约化后的单射

单排用 `python review/editions/build.py r1209`。[对照记录和数学复核](R1209.md)。

## R1210 第四章（21.14.4，iv）与 Seshadri 关于乘积上除子的证明

单排用 `python review/editions/build.py r1210`。[对照记录和数学复核](R1210.md)。

## R1211 秩的变化旁注和交维数过滤

单排用 `python review/editions/build.py r1211`。[对照记录和数学复核](R1211.md)。

## R1212 普通二次型增广的名称、二次核与乘法的次数

单排用 `python review/editions/build.py r1212`。[对照记录和数学复核](R1212.md)。

## R1213 第四章第一分册　约化后的稳定性、忠实平坦下降及极大理想

单排用 `python review/editions/build.py r1213`。[对照记录和数学复核](R1213.md)。

## R1214 第四章（2.7.3，ii）两仿射开集的限制及广中待刊文献辨析

单排用 `python review/editions/build.py r1214`。[对照记录和数学复核](R1214.md)。

## R1215 由切像恢复点与拐点处的三种长度

单排用 `python review/editions/build.py r1215`。[对照记录和数学复核](R1215.md)。

## R1216 命题 9 的自然同态与推论 10 的非零元

单排用 `python review/editions/build.py r1216`。[对照记录和数学复核](R1216.md)。

## R1217 第四章第一分册　Mori 命题中的有限中间环

单排用 `python review/editions/build.py r1217`。[对照记录和数学复核](R1217.md)。

## R1218 第四章（4.5.20）文献 [38] 的注脚定位与闭点粘合的泛性质

单排用 `python review/editions/build.py r1218`。[对照记录和数学复核](R1218.md)。

## R1219 固定中心、两处旧读与判别集的次数

单排用 `python review/editions/build.py r1219`。[对照记录和数学复核](R1219.md)。

## R1220 星号式的秩、圈出的连词与判别式的改笔

单排用 `python review/editions/build.py r1220`。[对照记录和数学复核](R1220.md)。

## R1221 第四章第一分册　高度一素理想的收缩和交

单排用 `python review/editions/build.py r1221`。[对照记录和数学复核](R1221.md)。

## R1222 第二卷（6.5.6–7）范数识别单位的条件及其对丰沛性的应用

单排用 `python review/editions/build.py r1222`。[对照记录和数学复核](R1222.md)。

## R1223 阿廷定理旁的有限点集批语

单排用 `python review/editions/build.py r1223`。[对照记录和数学复核](R1223.md)。

## R1224 补出的并号、余维界的方向与分歧等式

单排用 `python review/editions/build.py r1224`。[对照记录和数学复核](R1224.md)。

## R1225 第四章第一分册　第四章提要与可构造集的正像

单排用 `python review/editions/build.py r1225`。[对照记录和数学复核](R1225.md)。

## R1226 第二卷（2.7.3，ii）检验高次消失所需的最少移次数

单排用 `python review/editions/build.py r1226`。[对照记录和数学复核](R1226.md)。

## R1227 引理（13.3）的横截条件与平面投影

单排用 `python review/editions/build.py r1227`。[对照记录和数学复核](R1227.md)。

## R1228 普通非横截点与横截正则浸入

单排用 `python review/editions/build.py r1228`。[对照记录和数学复核](R1228.md)。

## R1229 第四章第一分册　拟紧态射、支配态射与不交和

单排用 `python review/editions/build.py r1229`。[对照记录和数学复核](R1229.md)。

## R1230 第二卷（2.8.8）移次比较同态的逐次判据

单排用 `python review/editions/build.py r1230`。[对照记录和数学复核](R1230.md)。

## R1231 余维改笔与三维射影空间中二次曲面的直线

单排用 `python review/editions/build.py r1231`。[对照记录和数学复核](R1231.md)。

## R1232 局部生成数的改笔和余核秩为零时的函子

单排用 `python review/editions/build.py r1232`。[对照记录和数学复核](R1232.md)。

## R1233 第四章第一分册　拟分离态射与换底

单排用 `python review/editions/build.py r1233`。[对照记录和数学复核](R1233.md)。

## R1234 第二卷（2.5.13）同态层比较中的有限表示条件

单排用 `python review/editions/build.py r1234`。[对照记录和数学复核](R1234.md)。

## R1235 两项 c）及同伦群指标的改写

单排用 `python review/editions/build.py r1235`。[对照记录和数学复核](R1235.md)。

## R1236 光滑型的手写补号与初等增广的可逆子模层

单排用 `python review/editions/build.py r1236`。[对照记录和数学复核](R1236.md)。

## R1237 第四章第一分册　拟分离性的开覆盖判据

单排用 `python review/editions/build.py r1237`。[对照记录和数学复核](R1237.md)。

## R1238 第二卷（3.4.3，ii）与（8.14.11）高次消失的统一界

单排用 `python review/editions/build.py r1238`。[对照记录和数学复核](R1238.md)。

## R1239 锥投影的三个记号及无截面的例

单排用 `python review/editions/build.py r1239`。[对照记录和数学复核](R1239.md)。

## R1240 初等奇点的重数、截面的记号及一般环境下的一次项

单排用 `python review/editions/build.py r1240`。[对照记录和数学复核](R1240.md)。

## R1241 第四章第一分册　局部有限型态射与几何点

单排用 `python review/editions/build.py r1241`。[对照记录和数学复核](R1241.md)。

## R1242 第二卷（8.7.5）至（8.7.7）顶点的逆像与到爆破的典范态射

单排用 `python review/editions/build.py r1242`。[对照记录和数学复核](R1242.md)。

## R1243 锥投影的纤维与（14.1，b）的增文

单排用 `python review/editions/build.py r1243`。[对照记录和数学复核](R1243.md)。

## R1244 几何约化的维数与初等增广的爆破

单排用 `python review/editions/build.py r1244`。[对照记录和数学复核](R1244.md)。

## R1245 第四章第一分册　本质有限型代数与分式环

单排用 `python review/editions/build.py r1245`。[对照记录和数学复核](R1245.md)。

## R1246 第二卷（8.8.4）与（8.8.5）典范态射的固有性与射影性

单排用 `python review/editions/build.py r1246`。[对照记录和数学复核](R1246.md)。

## R1247 有限子预概形上的根式性与三张普遍投影图

单排用 `python review/editions/build.py r1247`。[对照记录和数学复核](R1247.md)。

## R1248 三份法稿中的极化型与奇异点的方程

单排用 `python review/editions/build.py r1248`。[对照记录和数学复核](R1248.md)。

## R1249 第四章第一分册　局部有限表示与对角态射

单排用 `python review/editions/build.py r1249`。[对照记录和数学复核](R1249.md)。

## R1250 第二卷（8.11.7）收缩的唯一性与补集上的同构

单排用 `python review/editions/build.py r1250`。[对照记录和数学复核](R1250.md)。

## R1251 非空公理与任意扩域

单排用 `python review/editions/build.py r1251`。[对照记录和数学复核](R1251.md)。

## R1252 修正判别式的唯一性与直和公式

单排用 `python review/editions/build.py r1252`。[对照记录和数学复核](R1252.md)。

## R1253 第四章第一分册　更换生成元和浸入的定义理想

单排用 `python review/editions/build.py r1253`。[对照记录和数学复核](R1253.md)。

## R1254 第二卷（8.13.4，ii）齐次化的饱和与生成判别

单排用 `python review/editions/build.py r1254`。[对照记录和数学复核](R1254.md)。

## R1255 相切条件中的正负号

单排用 `python review/editions/build.py r1255`。[对照记录和数学复核](R1255.md)。

## R1256 标准型与平展覆盖

单排用 `python review/editions/build.py r1256`。[对照记录和数学复核](R1256.md)。

## R1257 第四章第一分册　有限代数的两种有限表示

单排用 `python review/editions/build.py r1257`。[对照记录和数学复核](R1257.md)。

## R1258 第二卷（3.1.10）与（3.1.11）零次代数和齐次谱的射影性

单排用 `python review/editions/build.py r1258`。[对照记录和数学复核](R1258.md)。

## R1259 十六目拟目与第 20 节旁记

单排用 `python review/editions/build.py r1259`。[对照记录和数学复核](R1259.md)。

## R1260 结构输运与逆像

单排用 `python review/editions/build.py r1260`。[对照记录和数学复核](R1260.md)。

## R1261 第四章第一分册　有限型态射及源的底空间

单排用 `python review/editions/build.py r1261`。[对照记录和数学复核](R1261.md)。

## R1262 第二卷（2.8.14）分次同态与同态层的基变换

单排用 `python review/editions/build.py r1262`。[对照记录和数学复核](R1262.md)。

## R1263 超平面与相对除子的参数

单排用 `python review/editions/build.py r1263`。[对照记录和数学复核](R1263.md)。

## R1264 轨道态射与泛点

单排用 `python review/editions/build.py r1264`。[对照记录和数学复核](R1264.md)。

## R1265 第四章第一分册　有限表示与拟分离

单排用 `python review/editions/build.py r1265`。[对照记录和数学复核](R1265.md)。

## R1266 第二卷（6.5.4）由范数恢复特征系数的条件

单排用 `python review/editions/build.py r1266`。[对照记录和数学复核](R1266.md)。

## R1267 关联概形、普遍截面及图中的模

单排用 `python review/editions/build.py r1267`。[对照记录和数学复核](R1267.md)。

## R1268 代数闭域上的标准型与二元反例

单排用 `python review/editions/build.py r1268`。[对照记录和数学复核](R1268.md)。

## R1269 第四章第一分册　一般底上的局部同构

单排用 `python review/editions/build.py r1269`。[对照记录和数学复核](R1269.md)。

## R1270 第二卷（7.3.5）至（7.3.7）有理截面的逐点延拓判据

单排用 `python review/editions/build.py r1270`。[对照记录和数学复核](R1270.md)。

## R1271 泛超平面所经过的点

单排用 `python review/editions/build.py r1271`。[对照记录和数学复核](R1271.md)。

## R1272 评注（16.12）的编号、正交群与平坦下降

单排用 `python review/editions/build.py r1272`。[对照记录和数学复核](R1272.md)。

## R1273 第四章第一分册　模的支集和统一消去指数

单排用 `python review/editions/build.py r1273`。[对照记录和数学复核](R1273.md)。

## R1274 第三卷第一分册（0，11.6.4.2）中左导出双函子的原印记号

单排用 `python review/editions/build.py r1274`。[对照记录和数学复核](R1274.md)。

## R1275 泛截面上的包含、相等与维数

单排用 `python review/editions/build.py r1275`。[对照记录和数学复核](R1275.md)。

## R1276 光滑正交群与局部平凡化的平方根条件

单排用 `python review/editions/build.py r1276`。[对照记录和数学复核](R1276.md)。

## R1277 第四章第一分册　可数覆盖与拟紧开集上的延拓问题

单排用 `python review/editions/build.py r1277`。[对照记录和数学复核](R1277.md)。

## R1278 第五章第三篇提要及页下手批

单排用 `python review/editions/build.py r1278`。[对照记录和数学复核](R1278.md)。

## R1279 第五章超平面篇（2.8）至（2.11）的三份法稿

单排用 `python review/editions/build.py r1279`。[对照记录和数学复核](R1279.md)。

## R1280 奇异集补稿的跨页续文及两处秩

单排用 `python review/editions/build.py r1280`。[对照记录和数学复核](R1280.md)。

## R1281 第四章第一分册　相对甚丰沛性与有限型条件

单排用 `python review/editions/build.py r1281`。[对照记录和数学复核](R1281.md)。

## R1282 射影丛篇（1.1）至（1.4）的秩和非空条件

单排用 `python review/editions/build.py r1282`。[对照记录和数学复核](R1282.md)。

## R1283 第五章超平面篇（2.12）和（2.13）的证明与两种泛点

单排用 `python review/editions/build.py r1283`。[对照记录和数学复核](R1283.md)。

## R1284 推论（1.5）的手写旁引和可逆模的延拓

单排用 `python review/editions/build.py r1284`。[对照记录和数学复核](R1284.md)。

## R1285 第四章第一分册　仿射判据和开浸入的直像

单排用 `python review/editions/build.py r1285`。[对照记录和数学复核](R1285.md)。

## R1286 可逆模的次数和射影丛态射的次数

单排用 `python review/editions/build.py r1286`。[对照记录和数学复核](R1286.md)。

## R1287 两种 Grassmann 维数差与“通过指定点”的条件

单排用 `python review/editions/build.py r1287`。[对照记录和数学复核](R1287.md)。

## R1288 一次态射、射影丛同构与群的旁注

单排用 `python review/editions/build.py r1288`。[对照记录和数学复核](R1288.md)。

## R1289 第四章第一分册　高次直像消没的一个可计算上界

单排用 `python review/editions/build.py r1289`。[对照记录和数学复核](R1289.md)。

## R1290 有效相对除子和可逆商的对偶

单排用 `python review/editions/build.py r1290`。[对照记录和数学复核](R1290.md)。

## R1291 泛超平面截面的几何性质与两种条号范围

单排用 `python review/editions/build.py r1291`。[对照记录和数学复核](R1291.md)。

## R1292 多重射影丛的部分次数与态射

单排用 `python review/editions/build.py r1292`。[对照记录和数学复核](R1292.md)。

## R1293 第四章第一分册　可构造集的不交分解及有限表示单态射

单排用 `python review/editions/build.py r1293`。[对照记录和数学复核](R1293.md)。

## R1294 相对除子的表示与换底后的单位

单排用 `python review/editions/build.py r1294`。[对照记录和数学复核](R1294.md)。

## R1295 泛截面的几何不可约性与引理的两条旧文

单排用 `python review/editions/build.py r1295`。[对照记录和数学复核](R1295.md)。

## R1296 除子族的固定点与划去的旧引言

单排用 `python review/editions/build.py r1296`。[对照记录和数学复核](R1296.md)。

## R1297 第四章第一分册　Chevalley 正像定理与滤过极限

单排用 `python review/editions/build.py r1297`。[对照记录和数学复核](R1297.md)。

## R1298 广义固定点与普遍概形稠密性

单排用 `python review/editions/build.py r1298`。[对照记录和数学复核](R1298.md)。

## R1299 可构造性、命题中的母集及末两项的调序

单排用 `python review/editions/build.py r1299`。[对照记录和数学复核](R1299.md)。

## R1300 除子线性系、关联除子与几何纤维

单排用 `python review/editions/build.py r1300`。[对照记录和数学复核](R1300.md)。

## R1301 第四章第一分册　到代数闭域的延拓与统一次数界

单排用 `python review/editions/build.py r1301`。[对照记录和数学复核](R1301.md)。

## R1302 无固定分支的线性系、深度与延拓的唯一性

单排用 `python review/editions/build.py r1302`。[对照记录和数学复核](R1302.md)。

## R1303 闭子集的像维数、旧（4.6）与（5.1）的移文

单排用 `python review/editions/build.py r1303`。[对照记录和数学复核](R1303.md)。

## R1304 命题（3.3）的非退化条件、直像与固定点

单排用 `python review/editions/build.py r1304`。[对照记录和数学复核](R1304.md)。

## R1305 第四章第一分册　泛纤维非空与模层的支集

单排用 `python review/editions/build.py r1305`。[对照记录和数学复核](R1305.md)。

## R1306 推论（3.4）的直像、概形论闭包及非平坦换底

单排用 `python review/editions/build.py r1306`。[对照记录和数学复核](R1306.md)。

## R1307 截面的对偶同态及正则性的开集

单排用 `python review/editions/build.py r1307`。[对照记录和数学复核](R1307.md)。

## R1308 推论（3.5）的析因假设与关联可逆模

单排用 `python review/editions/build.py r1308`。[对照记录和数学复核](R1308.md)。

## R1309 第四章第一分册　纤维的满射性、根式性和对角态射

单排用 `python review/editions/build.py r1309`。[对照记录和数学复核](R1309.md)。

## R1310 由可逆模刻画线性系与命题（4.1）

单排用 `python review/editions/build.py r1310`。[对照记录和数学复核](R1310.md)。

## R1311 附注（5.5）的分支判据和定理（5.6）的两份清单

单排用 `python review/editions/build.py r1311`。[对照记录和数学复核](R1311.md)。

## R1312 推论（4.2）的表示模、满同态与单位

单排用 `python review/editions/build.py r1312`。[对照记录和数学复核](R1312.md)。

## R1313 第四章第一分册　谱的像与滤过归纳极限

单排用 `python review/editions/build.py r1313`。[对照记录和数学复核](R1313.md)。

## R1314 格拉斯曼预概形与完全线性系

单排用 `python review/editions/build.py r1314`。[对照记录和数学复核](R1314.md)。

## R1315 任意超平面截面的几何连通性

单排用 `python review/editions/build.py r1315`。[对照记录和数学复核](R1315.md)。

## R1316 除子族的单态性和几何纤维上的检验

单排用 `python review/editions/build.py r1316`。[对照记录和数学复核](R1316.md)。

## R1317 第四章第一分册　可构造集的交与仿射源单态射

单排用 `python review/editions/build.py r1317`。[对照记录和数学复核](R1317.md)。

## R1318 射影标架的指标和截面

单排用 `python review/editions/build.py r1318`。[对照记录和数学复核](R1318.md)。

## R1319 有理参数的选取和有限平展换底

单排用 `python review/editions/build.py r1319`。[对照记录和数学复核](R1319.md)。

## R1320 从纤维上的单态性到截面相等

单排用 `python review/editions/build.py r1320`。[对照记录和数学复核](R1320.md)。

## R1321 第四章第一分册　从局部可构造集的交到仿射源表示

单排用 `python review/editions/build.py r1321`。[对照记录和数学复核](R1321.md)。

## R1322 无穷小扩张的旧节号与切空间

单排用 `python review/editions/build.py r1322`。[对照记录和数学复核](R1322.md)。

## R1323 命题（7.3）的两种范围及页边的总重数界

单排用 `python review/editions/build.py r1323`。[对照记录和数学复核](R1323.md)。

## R1324 线性系的子函子及参数丛的下降

单排用 `python review/editions/build.py r1324`。[对照记录和数学复核](R1324.md)。

## R1325 第四章第一分册　单点集、有限交与闭浸入

单排用 `python review/editions/build.py r1325`。[对照记录和数学复核](R1325.md)。

## R1326 线性系的成员和基准除子

单排用 `python review/editions/build.py r1326`。[对照记录和数学复核](R1326.md)。

## R1327 局部拟截面与有限平展多截面

单排用 `python review/editions/build.py r1327`。[对照记录和数学复核](R1327.md)。

## R1328 （4.4）后的说明与手补的末句

单排用 `python review/editions/build.py r1328`。[对照记录和数学复核](R1328.md)。

## R1329 第四章第一分册　点的闭包与底空间的诺特性

单排用 `python review/editions/build.py r1329`。[对照记录和数学复核](R1329.md)。

## R1330 信中深度条件的可构造性与量词

单排用 `python review/editions/build.py r1330`。[对照记录和数学复核](R1330.md)。

## R1331 例外超平面的两种不等式和倒印的七行退文

单排用 `python review/editions/build.py r1331`。[对照记录和数学复核](R1331.md)。

## R1332 倒向笔记的求和号、两个次数和一支斜箭头

单排用 `python review/editions/build.py r1332`。[对照记录和数学复核](R1332.md)。

## R1333 第四章第一分册　满态射与可构造拓扑

单排用 `python review/editions/build.py r1333`。[对照记录和数学复核](R1333.md)。

## R1334 拟目的“特殊”与正文的“指定类型”

单排用 `python review/editions/build.py r1334`。[对照记录和数学复核](R1334.md)。

## R1335 超平面截面的塞尔条件与嵌入点的长度

单排用 `python review/editions/build.py r1335`。[对照记录和数学复核](R1335.md)。

## R1336 旧号十六的题名与对称幂的对偶

单排用 `python review/editions/build.py r1336`。[对照记录和数学复核](R1336.md)。

## R1337 第四章第一分册　可构造拓扑上的紧性与环层

单排用 `python review/editions/build.py r1337`。[对照记录和数学复核](R1337.md)。

## R1338 从旧稿的反求式到线性系的基理想

单排用 `python review/editions/build.py r1338`。[对照记录和数学复核](R1338.md)。

## R1339 例外超平面、孤立点和域的扩张

单排用 `python review/editions/build.py r1339`。[对照记录和数学复核](R1339.md)。

## R1340 完全线性系的跨页手批与截面正则性的检验

单排用 `python review/editions/build.py r1340`。[对照记录和数学复核](R1340.md)。

## R1341 第四章第一分册　内点与一般化点

单排用 `python review/editions/build.py r1341`。[对照记录和数学复核](R1341.md)。

## R1342 同态的秩的变化与 Fitting 理想

单排用 `python review/editions/build.py r1342`。[对照记录和数学复核](R1342.md)。

## R1343 余深度的界与塞尔条件的阶数

单排用 `python review/editions/build.py r1343`。[对照记录和数学复核](R1343.md)。

## R1344 泛同态的秩分层与概形论闭包

单排用 `python review/editions/build.py r1344`。[对照记录和数学复核](R1344.md)。

## R1345 第四章第一分册　开态射与一般化点的提升

单排用 `python review/editions/build.py r1345`。[对照记录和数学复核](R1345.md)。

## R1346 子式理想的素性和严格秩层的概形论稠密性

单排用 `python review/editions/build.py r1346`。[对照记录和数学复核](R1346.md)。

## R1347 余法模的两种记号与扭曲三次曲线的切超平面

单排用 `python review/editions/build.py r1347`。[对照记录和数学复核](R1347.md)。

## R1348 截面逆像的余维与追加的纤维平坦性问题

单排用 `python review/editions/build.py r1348`。[对照记录和数学复核](R1348.md)。

## R1349 第四章第一分册　整闭包与续书目

单排用 `python review/editions/build.py r1349`。[对照记录和数学复核](R1349.md)。

## R1350 降秩处的余维上界与达到预期余维时的平坦性

单排用 `python review/editions/build.py r1350`。[对照记录和数学复核](R1350.md)。

## R1351 切超平面与剩余域扩张前后的消失阶

单排用 `python review/editions/build.py r1351`。[对照记录和数学复核](R1351.md)。

## R1352 格拉斯曼簇上的严格秩层与微分正合图

单排用 `python review/editions/build.py r1352`。[对照记录和数学复核](R1352.md)。

## R1353 第四章第一分册　记号索引与定义条号

单排用 `python review/editions/build.py r1353`。[对照记录和数学复核](R1353.md)。

## R1354 严格秩层的余法模及作者留待验证的两个方块

单排用 `python review/editions/build.py r1354`。[对照记录和数学复核](R1354.md)。

## R1355 奇异零点的主部模应当相对于哪个底

单排用 `python review/editions/build.py r1355`。[对照记录和数学复核](R1355.md)。

## R1356 特征同态的定义、横截判据与两种换底

单排用 `python review/editions/build.py r1356`。[对照记录和数学复核](R1356.md)。

## R1357 第四章第一分册　术语索引中的条件与定义位置

单排用 `python review/editions/build.py r1357`。[对照记录和数学复核](R1357.md)。

## R1358 第五章前言草稿中的分工与结果归属

单排用 `python review/editions/build.py r1358`。[对照记录和数学复核](R1358.md)。

## R1359 法稿第 39 页的两种正合列图

单排用 `python review/editions/build.py r1359`。[对照记录和数学复核](R1359.md)。

## R1360 结式与判别式的六项提纲

单排用 `python review/editions/build.py r1360`。[对照记录和数学复核](R1360.md)。

## R1361 第四章第一分册　原目录与正文题名

单排用 `python review/editions/build.py r1361`。[对照记录和数学复核](R1361.md)。

## R1362 周氏除子的关联族与一般非分歧性

单排用 `python review/editions/build.py r1362`。[对照记录和数学复核](R1362.md)。

## R1363 定理 8.7 中的两笔改文和线性束

单排用 `python review/editions/build.py r1363`。[对照记录和数学复核](R1363.md)。

## R1364 周氏除子的多次数及其支集

单排用 `python review/editions/build.py r1364`。[对照记录和数学复核](R1364.md)。

## R1365 第四章第一分册　形式左可逆与余法模的离散商

单排用 `python review/editions/build.py r1365`。[对照记录和数学复核](R1365.md)。

## R1366 判别式的关联图及换底后的重数

单排用 `python review/editions/build.py r1366`。[对照记录和数学复核](R1366.md)。

## R1367 定理 8.7 证明中的两幅图

单排用 `python review/editions/build.py r1367`。[对照记录和数学复核](R1367.md)。

## R1368 判别式的权和方程的直线

单排用 `python review/editions/build.py r1368`。[对照记录和数学复核](R1368.md)。

## R1369 第四章第一分册　清单三的两分册对照

单排用 `python review/editions/build.py r1369`。[对照记录和数学复核](R1369.md)。

## R1370 判别式的光滑开集与特征二的例外

单排用 `python review/editions/build.py r1370`。[对照记录和数学复核](R1370.md)。

## R1371 推论 8.8 的两稿及余维不等式

单排用 `python review/editions/build.py r1371`。[对照记录和数学复核](R1371.md)。

## R1372 改题为引理的两面与正规性

单排用 `python review/editions/build.py r1372`。[对照记录和数学复核](R1372.md)。

## R1373 第一卷　理想的根、幂零根与雅各布森根

单排用 `python review/editions/build.py r1373`。[对照记录和数学复核](R1373.md)。

## R1374 模素数的判别式与重数问题

单排用 `python review/editions/build.py r1374`。[对照记录和数学复核](R1374.md)。

## R1375 推论 8.9 的旁注与单态射的最大开集

单排用 `python review/editions/build.py r1375`。[对照记录和数学复核](R1375.md)。

## R1376 相切超平面、陈类与判别式的次数

单排用 `python review/editions/build.py r1376`。[对照记录和数学复核](R1376.md)。

## R1377 第一卷　进拓扑与预进拓扑

单排用 `python review/editions/build.py r1377`。[对照记录和数学复核](R1377.md)。

## R1378 雅可比理想的定义与换底

单排用 `python review/editions/build.py r1378`。[对照记录和数学复核](R1378.md)。

## R1379 附注 8.10 的唯一性旁注及推论 8.11 的旧条号

单排用 `python review/editions/build.py r1379`。[对照记录和数学复核](R1379.md)。

## R1380 雅可比子概形的补集与光滑点

单排用 `python review/editions/build.py r1380`。[对照记录和数学复核](R1380.md)。

## R1381 第一卷　素谱中闭集的唯一邻域

单排用 `python review/editions/build.py r1381`。[对照记录和数学复核](R1381.md)。

## R1382 雅可比子概形与表示的选择

单排用 `python review/editions/build.py r1382`。[对照记录和数学复核](R1382.md)。

## R1383 附注 8.12 中的直线例与两段编写提示

单排用 `python review/editions/build.py r1383`。[对照记录和数学复核](R1383.md)。

## R1384 雅可比滤过与迭代运算

单排用 `python review/editions/build.py r1384`。[对照记录和数学复核](R1384.md)。

## R1385 第三卷　平坦性的局部判据与雅各布森根

单排用 `python review/editions/build.py r1385`。[对照记录和数学复核](R1385.md)。

## R1386 诺特有序集与迭代运算的有限性

单排用 `python review/editions/build.py r1386`。[对照记录和数学复核](R1386.md)。

## R1387 夹页所问的深度条件与分支余维

单排用 `python review/editions/build.py r1387`。[对照记录和数学复核](R1387.md)。

## R1388 极大点处的多重雅可比子概形

单排用 `python review/editions/build.py r1388`。[对照记录和数学复核](R1388.md)。

## R1389 第三卷　固有形式态射的上同调拓扑与分次模

单排用 `python review/editions/build.py r1389`。[对照记录和数学复核](R1389.md)。

## R1390 有限态射后的两幅草图及偏导数

单排用 `python review/editions/build.py r1390`。[对照记录和数学复核](R1390.md)。

## R1391 几何正则性命题的跨页接续与高维相切纤维

单排用 `python review/editions/build.py r1391`。[对照记录和数学复核](R1391.md)。

## R1392 一张复印便条及准素扩张的英注

单排用 `python review/editions/build.py r1392`。[对照记录和数学复核](R1392.md)。

## R1393 第三卷　比较定理的仿射形式及乘法映射的编号

单排用 `python review/editions/build.py r1393`。[对照记录和数学复核](R1393.md)。

## R1394 Lefschetz 线性束、关联图与爆破中心

单排用 `python review/editions/build.py r1394`。[对照记录和数学复核](R1394.md)。

## R1395 （8.18）纸背划销稿及两处例外集

单排用 `python review/editions/build.py r1395`。[对照记录和数学复核](R1395.md)。

## R1396 线性束的横截性与爆破局部环

单排用 `python review/editions/build.py r1396`。[对照记录和数学复核](R1396.md)。

## R1397 第三卷　截断的起点与点上的完备化

单排用 `python review/editions/build.py r1397`。[对照记录和数学复核](R1397.md)。

## R1398 横截的线性束是否有预期维数的中心

单排用 `python review/editions/build.py r1398`。[对照记录和数学复核](R1398.md)。

## R1399 （9.4）、（9.5）缺文与奇点的唯一性

单排用 `python review/editions/build.py r1399`。[对照记录和数学复核](R1399.md)。

## R1400 （22）余法丛正合列及五式的退改

单排用 `python review/editions/build.py r1400`。[对照记录和数学复核](R1400.md)。

## R1401 第三卷　单支局部环、解析整与连通性

单排用 `python review/editions/build.py r1401`。[对照记录和数学复核](R1401.md)。

## R1402 一页三向草记与相切关联丛的两个积分

单排用 `python review/editions/build.py r1402`。[对照记录和数学复核](R1402.md)。

## R1403 不同的迹截面及其范数

单排用 `python review/editions/build.py r1403`。[对照记录和数学复核](R1403.md)。

## R1404 几何点的重数与不同的雅可比公式

单排用 `python review/editions/build.py r1404`。[对照记录和数学复核](R1404.md)。

## R1405 第三卷　同态模与各次 Ext 的完备化

单排用 `python review/editions/build.py r1405`。[对照记录和数学复核](R1405.md)。

## R1406 斜划稿中的三种函子与有限积

单排用 `python review/editions/build.py r1406`。[对照记录和数学复核](R1406.md)。

## R1407 末面的笛卡尔态射与覆盖族

单排用 `python review/editions/build.py r1407`。[对照记录和数学复核](R1407.md)。

## R1408 信中所问的平移与谱序列

单排用 `python review/editions/build.py r1408`。[对照记录和数学复核](R1408.md)。

## R1409 第三卷　剩余域上的单射性和形式完备化的邻域判据

单排用 `python review/editions/build.py r1409`。[对照记录和数学复核](R1409.md)。

## R1410 信封正反面的结式与判别式

单排用 `python review/editions/build.py r1410`。[对照记录和数学复核](R1410.md)。

## R1411 射影位移与无穷小运动的两个判据

单排用 `python review/editions/build.py r1411`。[对照记录和数学复核](R1411.md)。

## R1412 切层、法层与嵌入的两组上同调图

单排用 `python review/editions/build.py r1412`。[对照记录和数学复核](R1412.md)。

## R1413 第三卷　有限形式态射的拓扑条件和直像

单排用 `python review/editions/build.py r1413`。[对照记录和数学复核](R1413.md)。

## R1414 两种刚性与希尔伯特概形的一般点

单排用 `python review/editions/build.py r1414`。[对照记录和数学复核](R1414.md)。

## R1415 希尔伯特概形的微分研究与扩张图

单排用 `python review/editions/build.py r1415`。[对照记录和数学复核](R1415.md)。

## R1416 扩张的分裂与交换图的同构类

单排用 `python review/editions/build.py r1416`。[对照记录和数学复核](R1416.md)。

## R1417 第三卷　存在性定理中的支集与分离条件

单排用 `python review/editions/build.py r1417`。[对照记录和数学复核](R1417.md)。

## R1418 商的延拓与平方零理想的乘法

单排用 `python review/editions/build.py r1418`。[对照记录和数学复核](R1418.md)。

## R1419 商层无穷小延拓的两个条件

单排用 `python review/editions/build.py r1419`。[对照记录和数学复核](R1419.md)。

## R1420 从局部解到整体解的障碍

单排用 `python review/editions/build.py r1420`。[对照记录和数学复核](R1420.md)。

## R1421 第三卷　各阶商层与零化理想

单排用 `python review/editions/build.py r1421`。[对照记录和数学复核](R1421.md)。

## R1422 局部完全交的方程与延拓

单排用 `python review/editions/build.py r1422`。[对照记录和数学复核](R1422.md)。

## R1423 余法层、法层与逐阶延拓的核

单排用 `python review/editions/build.py r1423`。[对照记录和数学复核](R1423.md)。

## R1424 平坦商的判据及扩张障碍的阶数

单排用 `python review/editions/build.py r1424`。[对照记录和数学复核](R1424.md)。

## R1425 第三卷　左阿廷环上的正合性判据与长度

单排用 `python review/editions/build.py r1425`。[对照记录和数学复核](R1425.md)。

## R1426 解层、粘合障碍和底上的局部解

单排用 `python review/editions/build.py r1426`。[对照记录和数学复核](R1426.md)。

## R1427 商概形的切空间及光滑性疑点

单排用 `python review/editions/build.py r1427`。[对照记录和数学复核](R1427.md)。

## R1428 局部完全交的延拓与法层

单排用 `python review/editions/build.py r1428`。[对照记录和数学复核](R1428.md)。

## R1429 第三卷　核与余核的完备化及（7.4.7.2）勘误

单排用 `python review/editions/build.py r1429`。[对照记录和数学复核](R1429.md)。

## R1430 截面的余法层与一般系数的同态公式

单排用 `python review/editions/build.py r1430`。[对照记录和数学复核](R1430.md)。

## R1431 一阶无穷小扩张与扭子的提升

单排用 `python review/editions/build.py r1431`。[对照记录和数学复核](R1431.md)。

## R1432 有限域点、半直积和幺幂作用

单排用 `python review/editions/build.py r1432`。[对照记录和数学复核](R1432.md)。

## R1433 第三卷　秩不等式与三维正则局部环

单排用 `python review/editions/build.py r1433`。[对照记录和数学复核](R1433.md)。

## R1434 对数微分和两行谱序列

单排用 `python review/editions/build.py r1434`。[对照记录和数学复核](R1434.md)。

## R1435 二项复形的两种滤过和一个问号

单排用 `python review/editions/build.py r1435`。[对照记录和数学复核](R1435.md)。

## R1436 皮卡尔函子的切向量和延拓障碍

单排用 `python review/editions/build.py r1436`。[对照记录和数学复核](R1436.md)。

## R1437 第四章第二分册　雅各布森根与左模的换环

单排用 `python review/editions/build.py r1437`。[对照记录和数学复核](R1437.md)。

## R1438 由图的理想判定态射的提升

单排用 `python review/editions/build.py r1438`。[对照记录和数学复核](R1438.md)。

## R1439 Plücker 公式与正规化的直像

单排用 `python review/editions/build.py r1439`。[对照记录和数学复核](R1439.md)。

## R1440 局部余维之和与曲面上的理想层

单排用 `python review/editions/build.py r1440`。[对照记录和数学复核](R1440.md)。

## R1441 第四章第二分册　几何约化与纯不可分扩域

单排用 `python review/editions/build.py r1441`。[对照记录和数学复核](R1441.md)。

## R1442 Plücker 公式与分支交项

单排用 `python review/editions/build.py r1442`。[对照记录和数学复核](R1442.md)。

## R1443 平面曲线公式中的两个常数及双次数

单排用 `python review/editions/build.py r1443`。[对照记录和数学复核](R1443.md)。

## R1444 两族母线和双次数的两个差分

单排用 `python review/editions/build.py r1444`。[对照记录和数学复核](R1444.md)。

## R1445 第四章第二分册　局部长度与几何长度

单排用 `python review/editions/build.py r1445`。[对照记录和数学复核](R1445.md)。

## R1446 整闭包的直像与凝聚性

单排用 `python review/editions/build.py r1446`。[对照记录和数学复核](R1446.md)。

## R1447 商层的支集、局部长度和底域维数

单排用 `python review/editions/build.py r1447`。[对照记录和数学复核](R1447.md)。

## R1448 低次不可约射影曲线与线性系

单排用 `python review/editions/build.py r1448`。[对照记录和数学复核](R1448.md)。

## R1449 第四章第二分册　约化闭子预概形的最小定义域

单排用 `python review/editions/build.py r1449`。[对照记录和数学复核](R1449.md)。

## R1450 平面曲线的线性系与等号条件

单排用 `python review/editions/build.py r1450`。[对照记录和数学复核](R1450.md)。

## R1451 三次线性系与两种奇点

单排用 `python review/editions/build.py r1451`。[对照记录和数学复核](R1451.md)。

## R1452 无固定点、分离点与射影嵌入

单排用 `python review/editions/build.py r1452`。[对照记录和数学复核](R1452.md)。

## R1453 第四章第二分册　定义理想与局部维数

单排用 `python review/editions/build.py r1453`。[对照记录和数学复核](R1453.md)。

## R1454 非平面三次曲线的射影等价与非奇异性

单排用 `python review/editions/build.py r1454`。[对照记录和数学复核](R1454.md)。

## R1455 零维循环的次数和弱黎曼–罗赫公式

单排用 `python review/editions/build.py r1455`。[对照记录和数学复核](R1455.md)。

## R1456 双模映射的左右乘与交换子

单排用 `python review/editions/build.py r1456`。[对照记录和数学复核](R1456.md)。

## R1457 第四章第二分册　多项式环的维数

单排用 `python review/editions/build.py r1457`。[对照记录和数学复核](R1457.md)。

## R1458 可逆层的次数与曲线的丰沛性判据

单排用 `python review/editions/build.py r1458`。[对照记录和数学复核](R1458.md)。

## R1459 标量扩张、双模的对偶与半线性

单排用 `python review/editions/build.py r1459`。[对照记录和数学复核](R1459.md)。

## R1460 除子与曲线的黎曼–罗赫公式题签

单排用 `python review/editions/build.py r1460`。[对照记录和数学复核](R1460.md)。

## R1461 第四章第二分册　法向平坦性与深度

单排用 `python review/editions/build.py r1461`。[对照记录和数学复核](R1461.md)。

## R1462 伪析因性与曲线上除子的存在

单排用 `python review/editions/build.py r1462`。[对照记录和数学复核](R1462.md)。

## R1463 形式预概形上的有效除子与闭点的次数

单排用 `python review/editions/build.py r1463`。[对照记录和数学复核](R1463.md)。

## R1464 次数同态与曲线的弱黎曼–罗赫公式

单排用 `python review/editions/build.py r1464`。[对照记录和数学复核](R1464.md)。

## R1465 第四章第二分册　有限代数的完备性

单排用 `python review/editions/build.py r1465`。[对照记录和数学复核](R1465.md)。

## R1466 正除子之差与主除子的次数

单排用 `python review/editions/build.py r1466`。[对照记录和数学复核](R1466.md)。

## R1467 次数同态与低维固有概形的射影性

单排用 `python review/editions/build.py r1467`。[对照记录和数学复核](R1467.md)。

## R1468 有限态射与次数公式的改写

单排用 `python review/editions/build.py r1468`。[对照记录和数学复核](R1468.md)。

## R1469 第四章第二分册　半局部环的形式纤维和完备化的局部同态

单排用 `python review/editions/build.py r1469`。[对照记录和数学复核](R1469.md)。

## R1470 带系数的次数与各分支上的丰沛性判据

单排用 `python review/editions/build.py r1470`。[对照记录和数学复核](R1470.md)。

## R1471 正规情形的收尾与仿射曲线判据

单排用 `python review/editions/build.py r1471`。[对照记录和数学复核](R1471.md)。

## R1472 阿廷环上的曲线与两个射影性推论

单排用 `python review/editions/build.py r1472`。[对照记录和数学复核](R1472.md)。

## R1473 第四章第二分册　完备张量积与剩余域

单排用 `python review/editions/build.py r1473`。[对照记录和数学复核](R1473.md)。

## R1474 局部自由模的次数与行列式

单排用 `python review/editions/build.py r1474`。[对照记录和数学复核](R1474.md)。

## R1475 黎曼–罗赫公式的对称性与例外的除子类

单排用 `python review/editions/build.py r1475`。[对照记录和数学复核](R1475.md)。

## R1476 对称积的纤维与到射影直线的覆盖

单排用 `python review/editions/build.py r1476`。[对照记录和数学复核](R1476.md)。

## R1477 第四章第二分册　扎里斯基引理与约化性

单排用 `python review/editions/build.py r1477`。[对照记录和数学复核](R1477.md)。

## R1478 除子的虚亏格与弱黎曼–罗赫公式题签

单排用 `python review/editions/build.py r1478`。[对照记录和数学复核](R1478.md)。

## R1479 虚亏格与黎曼–罗赫定理

单排用 `python review/editions/build.py r1479`。[对照记录和数学复核](R1479.md)。

## R1480 虚亏格函数的定义与多项式性

单排用 `python review/editions/build.py r1480`。[对照记录和数学复核](R1480.md)。

## R1481 第四章第二分册　卓越环的完备化与闭纤维

单排用 `python review/editions/build.py r1481`。[对照记录和数学复核](R1481.md)。

## R1482 曲线和曲面上的公式与虚亏格

单排用 `python review/editions/build.py r1482`。[对照记录和数学复核](R1482.md)。

## R1483 唯一性证明的续文与弱黎曼–罗赫定理

单排用 `python review/editions/build.py r1483`。[对照记录和数学复核](R1483.md)。

## R1484 曲线的正规化与导子

单排用 `python review/editions/build.py r1484`。[对照记录和数学复核](R1484.md)。

## R1485 第四章第三分册　平坦性下降与雅各布森根

单排用 `python review/editions/build.py r1485`。[对照记录和数学复核](R1485.md)。

## R1486 导子的极点阶与小平消没定理

单排用 `python review/editions/build.py r1486`。[对照记录和数学复核](R1486.md)。

## R1487 曲线束与曲面的欧拉示性数

单排用 `python review/editions/build.py r1487`。[对照记录和数学复核](R1487.md)。

## R1488 虚亏格与曲面上的黎曼–罗赫公式

单排用 `python review/editions/build.py r1488`。[对照记录和数学复核](R1488.md)。

## R1489 第四章第三分册　爆破、开态射与粘合后的纤维

单排用 `python review/editions/build.py r1489`。[对照记录和数学复核](R1489.md)。

## R1490 曲线的射影性题签

单排用 `python review/editions/build.py r1490`。[对照记录和数学复核](R1490.md)。

## R1491 相伴的椭圆曲线丛与取商问题

单排用 `python review/editions/build.py r1491`。[对照记录和数学复核](R1491.md)。

## R1492 丰沛性的判据，从（ii）到（iii）再到（i）

单排用 `python review/editions/build.py r1492`。[对照记录和数学复核](R1492.md)。

## R1493 第四章第四分册　相邻商环的正合列与形式光滑性的拓扑条件

单排用 `python review/editions/build.py r1493`。[对照记录和数学复核](R1493.md)。

## R1494 丰沛性的三个等价条件

单排用 `python review/editions/build.py r1494`。[对照记录和数学复核](R1494.md)。

## R1495 数值等价与一族正除子

单排用 `python review/editions/build.py r1495`。[对照记录和数学复核](R1495.md)。

## R1496 全书计划与第七章的范围

单排用 `python review/editions/build.py r1496`。[对照记录和数学复核](R1496.md)。

## R1497 第四章第四分册　有限平展代数的提升与闭点检验

单排用 `python review/editions/build.py r1497`。[对照记录和数学复核](R1497.md)。

## R1498 第七章中的阿贝尔概形与对偶性

单排用 `python review/editions/build.py r1498`。[对照记录和数学复核](R1498.md)。

## R1499 经典群的扭子、Picard 概形及留数与对偶性

单排用 `python review/editions/build.py r1499`。[对照记录和数学复核](R1499.md)。

## R1500 平展上同调、基本群与拟增列的章节

单排用 `python review/editions/build.py r1500`。[对照记录和数学复核](R1500.md)。

## R1501 第四章第四分册　平坦性的局部判据和闭纤维的微分模

单排用 `python review/editions/build.py r1501`。[对照记录和数学复核](R1501.md)。

## R1502 广义雅可比簇与阿贝尔概形专章的取舍

单排用 `python review/editions/build.py r1502`。[对照记录和数学复核](R1502.md)。

## R1503 如何处理同已有文献重复的内容

单排用 `python review/editions/build.py r1503`。[对照记录和数学复核](R1503.md)。

## R1504 导出范畴与第三章续稿

单排用 `python review/editions/build.py r1504`。[对照记录和数学复核](R1504.md)。

## R1505 第四章第四分册　亨泽尔环、雅各布森根与闭点集的逆像

单排用 `python review/editions/build.py r1505`。[对照记录和数学复核](R1505.md)。

## R1506 相交理论应放在哪里

单排用 `python review/editions/build.py r1506`。[对照记录和数学复核](R1506.md)。

## R1507 各章的依存关系和次序

单排用 `python review/editions/build.py r1507`。[对照记录和数学复核](R1507.md)。

## R1508 两组章节与第三章的作用

单排用 `python review/editions/build.py r1508`。[对照记录和数学复核](R1508.md)。

## R1509 第四章第四分册　幂等元的提升怎样经过同态的像

单排用 `python review/editions/build.py r1509`。[对照记录和数学复核](R1509.md)。

## R1510 重版与另行出版的取舍

单排用 `python review/editions/build.py r1510`。[对照记录和数学复核](R1510.md)。

## R1511 有支集上同调与射影对偶的取舍

单排用 `python review/editions/build.py r1511`。[对照记录和数学复核](R1511.md)。

## R1512 第六节与锥顶的局部上同调

单排用 `python review/editions/build.py r1512`。[对照记录和数学复核](R1512.md)。

## R1513 第四章第四分册　直积分解的因子次序和有限平展代数的根

单排用 `python review/editions/build.py r1513`。[对照记录和数学复核](R1513.md)。

## R1514 从曲线上的除子到另立一章

单排用 `python review/editions/build.py r1514`。[对照记录和数学复核](R1514.md)。

## R1515 新章题名与除子取循环的相容性

单排用 `python review/editions/build.py r1515`。[对照记录和数学复核](R1515.md)。

## R1516 第三章重版与两部书的读者

单排用 `python review/editions/build.py r1516`。[对照记录和数学复核](R1516.md)。

## R1517 第四章第四分册　半局部环的亨泽尔化和严格亨泽尔化

单排用 `python review/editions/build.py r1517`。[对照记录和数学复核](R1517.md)。

## R1518 讨论班单行本与第三章重版的时间

单排用 `python review/editions/build.py r1518`。[对照记录和数学复核](R1518.md)。

## R1519 有多少工作值得重做

单排用 `python review/editions/build.py r1519`。[对照记录和数学复核](R1519.md)。

## R1520 两种谱的记号和拟收入的讨论班

单排用 `python review/editions/build.py r1520`。[对照记录和数学复核](R1520.md)。

## R1521 第四章第四分册　正则序列的归纳与有限生成性的作用

单排用 `python review/editions/build.py r1521`。[对照记录和数学复核](R1521.md)。

## R1522 写到第八章以后

单排用 `python review/editions/build.py r1522`。[对照记录和数学复核](R1522.md)。

## R1523 合著者、编写责任和新结果的归属

单排用 `python review/editions/build.py r1523`。[对照记录和数学复核](R1523.md)。

## R1524 正则方程逐阶提升与中间商的分离性

单排用 `python review/editions/build.py r1524`。[对照记录和数学复核](R1524.md)。

## R1525 第四章第四分册　正则序列判据中的零次同调

单排用 `python review/editions/build.py r1525`。[对照记录和数学复核](R1525.md)。

## R1526 平坦商的两支满射及其核

单排用 `python review/editions/build.py r1526`。[对照记录和数学复核](R1526.md)。

## R1527 判别式的退文与四元二次型的奇点

单排用 `python review/editions/build.py r1527`。[对照记录和数学复核](R1527.md)。

## R1528 纸背第六行的代词和连通性引文

单排用 `python review/editions/build.py r1528`。[对照记录和数学复核](R1528.md)。

## R1529 第四章第四分册　生成元的齐次性与逐次分离

单排用 `python review/editions/build.py r1529`。[对照记录和数学复核](R1529.md)。

## R1530 （9.5）两稿的条件和几何整性

单排用 `python review/editions/build.py r1530`。[对照记录和数学复核](R1530.md)。

## R1531 旧命题（4.6）的退字、八项性质与参数开性

单排用 `python review/editions/build.py r1531`。[对照记录和数学复核](R1531.md)。

## R1532 （7.1）的多截面和有限平展换底

单排用 `python review/editions/build.py r1532`。[对照记录和数学复核](R1532.md)。

## R1533 第四章第四分册　广中判据中的子商与雅各布森根

单排用 `python review/editions/build.py r1533`。[对照记录和数学复核](R1533.md)。

## R1534 （7.4）左批和经过指定点的拟截面

单排用 `python review/editions/build.py r1534`。[对照记录和数学复核](R1534.md)。

## R1535 （8.1）的改笔和有限域上的线性束

单排用 `python review/editions/build.py r1535`。[对照记录和数学复核](R1535.md)。

## R1536 （8.2）末段的两道短斜笔与截面的包含关系

单排用 `python review/editions/build.py r1536`。[对照记录和数学复核](R1536.md)。

## R1537 第四章第四分册　广中判据的相伴素理想与常数项

单排用 `python review/editions/build.py r1537`。[对照记录和数学复核](R1537.md)。

## R1538 （8.7）的退字与第一投影

单排用 `python review/editions/build.py r1538`。[对照记录和数学复核](R1538.md)。

## R1539 （8.7）两幅图的异文与求核的换底

单排用 `python review/editions/build.py r1539`。[对照记录和数学复核](R1539.md)。

## R1540 （8.8）超奇异点及其像的余维

单排用 `python review/editions/build.py r1540`。[对照记录和数学复核](R1540.md)。

## R1541 第四章第四分册　广中判据的三层归纳与子模的交

单排用 `python review/editions/build.py r1541`。[对照记录和数学复核](R1541.md)。

## R1542 （4.3）的维数改笔与幂映射的截面

单排用 `python review/editions/build.py r1542`。[对照记录和数学复核](R1542.md)。

## R1543 （5.2）的纤维模与截面的特化

单排用 `python review/editions/build.py r1543`。[对照记录和数学复核](R1543.md)。

## R1544 （8.2）的叠字与最大超额的参数集

单排用 `python review/editions/build.py r1544`。[对照记录和数学复核](R1544.md)。

## R1545 第四章第四分册　广中判据中两种幂的交

单排用 `python review/editions/build.py r1545`。[对照记录和数学复核](R1545.md)。

## R1546 （13.3）附记的中心与有理正规曲线

单排用 `python review/editions/build.py r1546`。[对照记录和数学复核](R1546.md)。

## R1547 （13.4，c）泛中心与充分一般的截面

单排用 `python review/editions/build.py r1547`。[对照记录和数学复核](R1547.md)。

## R1548 （13.4，d）一般基底上的邻域与截面处的有限表示

单排用 `python review/editions/build.py r1548`。[对照记录和数学复核](R1548.md)。

## R1549 第四章第四分册　广中判据的系数提升

单排用 `python review/editions/build.py r1549`。[对照记录和数学复核](R1549.md)。

## R1550 （13.4，e）同伦群与普遍主丛

单排用 `python review/editions/build.py r1550`。[对照记录和数学复核](R1550.md)。

## R1551 第 15 目　图（D）的非空公理与分支的维数

单排用 `python review/editions/build.py r1551`。[对照记录和数学复核](R1551.md)。

## R1552 第 15 目　相切的参数与纤维维数的跳跃

单排用 `python review/editions/build.py r1552`。[对照记录和数学复核](R1552.md)。

## R1553 第四章第四分册　广中判据后的两则附注

单排用 `python review/editions/build.py r1553`。[对照记录和数学复核](R1553.md)。

## R1554 第 15 目信末　从泛截面到一般截面

单排用 `python review/editions/build.py r1554`。[对照记录和数学复核](R1554.md)。

## R1555 几何初等奇点　主部在一点的值

单排用 `python review/editions/build.py r1555`。[对照记录和数学复核](R1555.md)。

## R1556 相异的切线与剩余域的可分性

单排用 `python review/editions/build.py r1556`。[对照记录和数学复核](R1556.md)。

## R1557 第四章第四分册　法向平坦与庞加莱级数

单排用 `python review/editions/build.py r1557`。[对照记录和数学复核](R1557.md)。

## R1558 几何初等的定义及不可分的情形

单排用 `python review/editions/build.py r1558`。[对照记录和数学复核](R1558.md)。

## R1559 光滑二次型　判别式所在线丛

单排用 `python review/editions/build.py r1559`。[对照记录和数学复核](R1559.md)。

## R1560 二次超曲面的射影维数与极化核

单排用 `python review/editions/build.py r1560`。[对照记录和数学复核](R1560.md)。

## R1561 第四章第四分册　沿两层正则闭子预概形的法向平坦性

单排用 `python review/editions/build.py r1561`。[对照记录和数学复核](R1561.md)。

## R1562 标准二次型与判别式的含量

单排用 `python review/editions/build.py r1562`。[对照记录和数学复核](R1562.md)。

## R1563 修正判别式　先除以二再特化

单排用 `python review/editions/build.py r1563`。[对照记录和数学复核](R1563.md)。

## R1564 修正判别式的函子性与唯一性

单排用 `python review/editions/build.py r1564`。[对照记录和数学复核](R1564.md)。

## R1565 第四章第四分册　射影极限上的正则序列与正则浸入

单排用 `python review/editions/build.py r1565`。[对照记录和数学复核](R1565.md)。

## R1566 正交直和的修正判别式

单排用 `python review/editions/build.py r1566`。[对照记录和数学复核](R1566.md)。

## R1567 光滑二次型的四个等价条件

单排用 `python review/editions/build.py r1567`。[对照记录和数学复核](R1567.md)。

## R1568 域上二次型的标准化与扩张次数

单排用 `python review/editions/build.py r1568`。[对照记录和数学复核](R1568.md)。

## R1569 第四章第四分册　横截正则性与射影极限

单排用 `python review/editions/build.py r1569`。[对照记录和数学复核](R1569.md)。

## R1570 保持二次型的同构函子与平展局部截面

单排用 `python review/editions/build.py r1570`。[对照记录和数学复核](R1570.md)。

## R1571 结构输运、对标准型求值与星号态射的微分

单排用 `python review/editions/build.py r1571`。[对照记录和数学复核](R1571.md)。

## R1572 判别式可逆的开集与双星号态射的忠实平坦性

单排用 `python review/editions/build.py r1572`。[对照记录和数学复核](R1572.md)。

## R1573 第四章第四分册　正则序列与沿子集的深度

单排用 `python review/editions/build.py r1573`。[对照记录和数学复核](R1573.md)。

## R1574 三星号态射与齐性空间的边批

单排用 `python review/editions/build.py r1574`。[对照记录和数学复核](R1574.md)。

## R1575 奇秩二次型的分拆与轨道态射的几何泛纤维

单排用 `python review/editions/build.py r1575`。[对照记录和数学复核](R1575.md)。

## R1576 光滑性与标准型的等价及极化核的补模

单排用 `python review/editions/build.py r1576`。[对照记录和数学复核](R1576.md)。

## R1577 第四章第四分册　沿闭集的深度与平坦换底

单排用 `python review/editions/build.py r1577`。[对照记录和数学复核](R1577.md)。

## R1578 作者关于判别式名称的按语

单排用 `python review/editions/build.py r1578`。[对照记录和数学复核](R1578.md)。

## R1579 评注（16.12）的条号、正交群与同像条件

单排用 `python review/editions/build.py r1579`。[对照记录和数学复核](R1579.md)。

## R1580 评注（16.12）的主齐性纤维丛与结构群

单排用 `python review/editions/build.py r1580`。[对照记录和数学复核](R1580.md)。

## R1581 第四章第四分册　纤维深度的开性与逆紧性

单排用 `python review/editions/build.py r1581`。[对照记录和数学复核](R1581.md)。

## R1582 评注（16.12）末的函子与平坦下降

单排用 `python review/editions/build.py r1582`。[对照记录和数学复核](R1582.md)。

## R1583 （16.13）正交群的光滑性与平展平凡化

单排用 `python review/editions/build.py r1583`。[对照记录和数学复核](R1583.md)。

## R1584 （16.13）有限平展平凡化的邻域

单排用 `python review/editions/build.py r1584`。[对照记录和数学复核](R1584.md)。

## R1585 第四章第四分册　闭集之外的截面与延拓

单排用 `python review/editions/build.py r1585`。[对照记录和数学复核](R1585.md)。

## R1586 （16.14）非完美域上的秩一反例

单排用 `python review/editions/build.py r1586`。[对照记录和数学复核](R1586.md)。

## R1587 （16.14）商扭子与结构群的约化

单排用 `python review/editions/build.py r1587`。[对照记录和数学复核](R1587.md)。

## R1588 （16.14）局部底的末句与有限覆盖的次数

单排用 `python review/editions/build.py r1588`。[对照记录和数学复核](R1588.md)。

## R1589 第四章第四分册　沿闭集的深度与限制同态

单排用 `python review/editions/build.py r1589`。[对照记录和数学复核](R1589.md)。

## R1590 奇异零点与超奇异零点的定义

单排用 `python review/editions/build.py r1590`。[对照记录和数学复核](R1590.md)。

## R1591 附注 4 的纤维判据与换基

单排用 `python review/editions/build.py r1591`。[对照记录和数学复核](R1591.md)。

## R1592 命题 5 的第三项与两行退文

单排用 `python review/editions/build.py r1592`。[对照记录和数学复核](R1592.md)。

## R1593 第四章第四分册　第 20 节导言　亚纯函数与伪态射

单排用 `python review/editions/build.py r1593`。[对照记录和数学复核](R1593.md)。

## R1594 奇异零点预概形与修正行列式的手注

单排用 `python review/editions/build.py r1594`。[对照记录和数学复核](R1594.md)。
