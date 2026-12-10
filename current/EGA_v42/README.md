# 第42版中文译校稿

第11节从节题、导言与首个原注至（11.10.10）末，含十个小节、全部证明及第四分册清单三B第32项对（11.3.14）的作者增补。

下一处为 EGAIV.3.pdf 物理第172页（原印第173页）第12节节题，接第12.0小节导言、通用记号的说明及（12.0.1）、（12.0.2）。

[合订本](main.pdf) · [第11节单行本](section11.pdf) · [完整可编辑 TeX](single.tex) · [底本页码](SOURCE_MAP.md) · [校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)

先前未发布的同范围译稿曾编译至（11.10.10）。本次根据影印重建，未能取得先前 TeX、PDF 与之逐字或逐字节比对。

用含 ctex、Fandol、tikz-cd 等依赖的 XeLaTeX 编译。运行 `bash build.sh` 从上版 single.tex 和本版章节重建并各编译三遍。独立的 single.tex 和单行本 TeX 可直接编译。使用 PyMuPDF 和 Python 3 运行 `python3 check_edition.py` 核验条目、页界及上版正文，交付原件可用 `sha256sum -c SHA256SUMS.txt` 核验。
