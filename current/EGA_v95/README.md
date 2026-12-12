# 第95版　平坦性与余维1循环

| 读本 | PDF | 可独立编译的 TeX |
|---|---|---|
| 第一卷第0章第6节，附第一卷原著书目 | [10页](flat.pdf) | [flat.tex](flat.tex) |
| 第四章第四分册21.10，循环适用范围订正本 | [20页](cycles.pdf) | [cycles.tex](cycles.tex) |
| 工作合订本 | [2182页](main.pdf)，[第6节](main.pdf#page=96)，[21.10](main.pdf#page=1814) | [single.tex](single.tex) |

本版逐页回校第一卷原印54–60页的第6节，保留初刊证明、原注与跳号，将两处作者改文和译者说明分别排印。另校第四章第21.10小节一般循环的适用范围。该小节的单行本包含已有完整工作译文，本次专项核对范围见[校勘记录](COLLATION.md)。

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

[生成脚本](build.py)锁定第94版 single.tex 的 SHA-256，以 [section6.tex](section6.tex) 替换该节，并按限定范围修订21.10、前言、索引链接及清单一括号。直接编辑三份整本源码前请另存，运行构建会再生成三份 TeX。仅重编两份单行本可运行 `bash build.sh --booklet`。复核需第90版 CORPUS.json 与原件 Git 对象。更改译稿后经对照再用两个检查脚本的 `--record` 选项重写对应记录，并更新交接和摘要。

[检查结果](CHECKS.json)记录页数、散列值、交叉引用与警告。本版已查看两单行本全部页面及合订本相关分页，未逐页目检合订本全部旧稿。仍有松散排版与数学字体字号替代提示。
