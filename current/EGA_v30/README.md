# 《代数几何基础》中文译校 · 第三十版

第四章第二分册第3节《相伴素循环与准素分解》已从无编号导言连续译至命题（3.4.9）证明末。初刊四个小节共39个主编号条目及4个附属引理，并收入第四分册的两项正式增补。连同增补共有13个编号公式，另有（3.3.6）的交换图。原印、作者后出修订和译者对数学问题的说明分别标明。

合订本共1312页，新增正文位于PDF物理第1011至1031页。第3节单行本共24页。两份 PDF 均使用 XeLaTeX 三遍编译，条号与公式号检查见 CHECKS.json，抽页目检数据见 VISUAL.json。

下一处为第二分册 EGAIV.2.pdf 物理第49页（原印第52页）的第4节“代数预概形的基域变换”。从第4.1小节“代数预概形的维数”的标题、两段导言接起，再译定义（4.1.1）。

- [合订本](main.pdf) · [合订本独立 TeX](single.tex)
- [第3节单行本](section3.pdf) · [单行本独立 TeX](section3.tex) · [可编辑正文](section3-body.tex)
- [本版校勘记录](COLLATION.md) · [底本页码](SOURCE_MAP.md) · [未决事项](PENDING_ISSUES.md)

用 XeLaTeX 将 single.tex 或 section3.tex 独立编译三遍即可。编辑 section3-body.tex 或 frontmatter.tex 后，运行 `bash build.sh`，脚本用 ../EGA_v29/single.tex 重建两份单文件源码并编译；可另传 `--base 文件路径`。需要 TeX Live 的 CTeX、Fandol 字体和导言所列宏包。在本目录运行 `sha256sum -c SHA256SUMS.txt` 可核对交付文件，重新编译时 PDF 生成时间可能不同。
