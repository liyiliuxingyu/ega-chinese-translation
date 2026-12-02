# 《代数几何基础》中文译校 · 第二十九版

本版在第二十八版合订本中接入正式第四章第二分册第2节《基变换与平坦性》全文。原书第5–35页对应仓库法文 PDF 的物理第2–32页。下一处为物理第33页（原印第36页）的第3节导言及定义（3.1.1）。

- [全书已译部分合订本](main.pdf) · [合订本独立 TeX](single.tex)
- [第2节单行本](section2.pdf) · [单行本独立 TeX](section2.tex) · [可编辑连续正文](section2-body.tex)
- [译校记录](COLLATION.md) · [底本页码](SOURCE_MAP.md) · [接续位置](CONTINUE_HERE.md) · [未决事项](PENDING_ISSUES.md)
- [上版累计校勘报告](../EGA_v28/report.pdf)

以 XeLaTeX 编译。单独下载的 single.tex 或 section2.tex 都可在具备 CTeX、Fandol 字体和所用宏包的 TeX Live 环境中独立编译三遍。编辑 section2-body.tex 或 frontmatter.tex 后，在完整仓库的本目录运行 bash build.sh 。脚本从 ../EGA_v28/single.tex 的固定 SHA-256 原稿重新生成两个独立 TeX，再编译 PDF。也可向 build.sh 传入 --base 和已下载的第28版 single.tex 路径。完整仓库包含既有排版资源。下载本目录的全部文件后，可先运行 `sha256sum -c SHA256SUMS.txt` 核对交付文件。重新编译可能改变 PDF 内部的制作时间。

第28版定稿的单文件 SHA-256 为 1811e26146cd60d8590d3fd349cc684e8b9d55a36bc8187ea4bc5e943c8efa5e。原卷、分册与物理页的对应见 SOURCE_MAP.md。译文中的手稿疑处与后出勘误沿用原标注，新增的译者订正注明依据。
