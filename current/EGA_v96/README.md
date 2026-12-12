# 第96版　进制环与除子直像

| 读本 | PDF | 可独立编译的 TeX |
|---|---|---|
| 第一卷第0章 7.1–7.4，附第一卷原著书目 | [14 页](adic.pdf) | [adic.tex](adic.tex) |
| 第四章（21.10.17）和两个引理 | [6 页](direct.pdf) | [direct.tex](direct.tex) |
| 工作合订本 | [2182 页](main.pdf)，[进制环](main.pdf#page=103)，[除子直像](main.pdf#page=1826) | [single.tex](single.tex) |

本版逐页回校第一卷原印60–69页连续39条，含一幅交换图。清单二 B 第3条所述闭性条件、清单一所改下标分别列出。第四章第四分册原印297–301页另核（21.10.17）整个证明，补回既约准素分解的唯一性，校正三处直和上标。见[校勘记录](COLLATION.md)。

[底本页表](SOURCE_MAP.md) · [逐条编号](NUMBERING.md) · [全库清点](INVENTORY.md) · [第四章定位](IV_SECTIONS.md) · [未决表](PENDING_ISSUES.md) · [最新断点](CONTINUE_HERE.md) · [交接状态](HANDOVER_STATE.json)

## 编译和复核

在本目录运行。需 Git、Bash、Python 3、PyMuPDF、XeLaTeX、ctexbook 及导言所列 AMS、tikz-cd、mathrsfs、needspace、footmisc、hyperref 等宏包。随库第28版环境脚本可补充中文 TeX 依赖。先检查发布文件，重编时 PDF 时间戳等会改变字节摘要。

```bash
sha256sum -c SHA256SUMS.txt
python3 check_edition.py
python3 audit_corpus.py
bash build.sh
python3 check_edition.py --logs
```

[生成脚本](build.py)锁定第95版 single.tex 的 SHA-256，以 [section7.tex](section7.tex) 和 [length.tex](length.tex) 替换相应两段，并修改前言及索引链接。直接编辑三份整本源码前请另存，运行构建会再生成三份 TeX。仅重编两份单行本可运行 `bash build.sh --booklet`。复核需第90版 CORPUS.json 与原件 Git 对象。更改译稿后经对照再用两个检查脚本的 `--record` 选项重写对应记录，并更新交接和摘要。

[检查结果](CHECKS.json)记录页数、散列值、交叉引用与警告。本版已查看两单行本全部页面及合订本相关分页，未逐页目检合订本全部旧稿。仍有松散排版与数学字体字号替代提示。
