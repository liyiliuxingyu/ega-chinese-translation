# 第97版　进制环、第一章导言与投影公式

| 读本 | PDF 及本次回校起页 | 可独立编译的 TeX |
|---|---|---|
| 第一卷第0章第7节，附第一章提要、导言和第一卷书目 | [27 页](adic.pdf)，[7.5](adic.pdf#page=12)，[第一章](adic.pdf#page=25) | [adic.tex](adic.tex) |
| 第四章 21.10 余维1循环的逆像与直像 | [20 页](cycles.pdf)，[投影公式](cycles.pdf#page=18) | [cycles.tex](cycles.tex) |
| 工作合订本 | [2182 页](main.pdf)，[7.5](main.pdf#page=115)，[第一章](main.pdf#page=457)，[投影公式](main.pdf#page=1831) | [single.tex](single.tex) |

第一卷据原印69–79页接校34条，合前版共73条。核对两种索引11行、目录5项、第一章提要10项及导言。第四章据第四分册原印301–302页核（21.10.18–19）及证明，补回七处闭包横线和跨页的态射条件。作者改文、译者说明和保留疑点见[校勘记录](COLLATION.md)。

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

[生成脚本](build.py)锁定第96版 single.tex 的 SHA-256，以 [section7b.tex](section7b.tex)、[intro.tex](intro.tex) 和 [projection.tex](projection.tex) 替换相应三段，并修改前言及索引链接。直接编辑三份整本源码前请另存，运行构建会再生成三份 TeX。仅重编两份单行本可运行 `bash build.sh --booklet`。复核需第90版 CORPUS.json 与原件 Git 对象。更改译稿后经对照再用两个检查脚本的 `--record` 选项重写对应记录，并更新交接和摘要。

[检查结果](CHECKS.json)记录页数、散列值、交叉引用与警告。本版已查看两单行本全部页面及合订本相关分页，未逐页目检合订本全部旧稿。仍有松散排版与数学字体字号替代提示。
