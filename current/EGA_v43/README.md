# 第43版中文译校稿

第12节从第12.0小节导言至（12.3.4）证明末，含纤维的局部与整体性质、局部上同调性质与第四分册清单三B第33项对（12.1.2，i）的替换和说明。

[第12节单行本](section12.pdf) · [合订本](main.pdf) · [完整可编辑 TeX](single.tex) · [底本页码](SOURCE_MAP.md) · [校勘记录](COLLATION.md) · [未决表](PENDING_ISSUES.md)。

EGAIV.3.pdf 物理第186页（原印第187页）下部第13节“等维态射”节题与导言；导言跨至物理187页（原印188页），随后为第13.1小节与（13.1.1）。

`bash build.sh` 以第42版 `single.tex` 和本版章节重建两份源稿，并用 XeLaTeX 各编译三遍。须有 ctex、Fandol 及 tikz-cd 等所用宏包。两份完整 TeX 也可各自直接编译。`python3 check_edition.py` 使用 PyMuPDF 检查正文编号、PDF 页界、旧稿保留与章节整合；`sha256sum -c SHA256SUMS.txt` 校验分发原件。
