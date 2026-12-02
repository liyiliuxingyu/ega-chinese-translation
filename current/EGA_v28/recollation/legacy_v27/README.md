# 代数几何基础 · 第二十七版

本版逐段回校第三篇第0至2节，自§0标题至（2.13）证明末。当前进度与下一页见 CONTINUE_HERE.md，分条页码见 SOURCE_MAP.md。以 main.pdf 阅读合订本，以 report.pdf 查阅累计译校报告。

## 构建

在本目录运行下列命令。需要 XeLaTeX、TeX Live 的标准宏包和 Python。随工程保存既有 CTeX、xeCJK 与默认 Fandol 字体资源。最后两项 PDF 检查需 PyMuPDF。

```sh
bash build.sh --verify-single
python3 -B checks/check_build_logs.py
python3 -B checks/compare_current_pdfs.py
```

main.tex、report.tex 为模块入口。single.tex 与 report_single.tex 已展开正文与报告的全部输入。preamble.tex 保留书类、字体和版心默认设置。完整仓库保存旧版工程与Dot档案。
