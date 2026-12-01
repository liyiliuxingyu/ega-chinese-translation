# EGA 中文合订本 · 第二十五版

main.tex 与 report.tex 为模块入口，single.tex 与 report_single.tex 是精确展开的独立源码。对应PDF为 main.pdf、report.pdf。第二十五版回校第二篇§17，范围、数学限度及新对话接续见 CONTINUE_HERE.md。前版工程状态见 recollation/legacy_v24/。

## 复现

使用 XeLaTeX 与实际 CTeX 宏包、相关 TeX Live 依赖。随工程有ctex/xeCJK/Fandol等实际资源及许可。preamble.tex 保持前版原字节，默认字体、版心、标题样式不改。

```sh
bash build.sh --verify-single
python3 -B checks/check_build_logs.py
python3 -B checks/compare_current_pdfs.py
```

如同目录有真实第二十四版，可再运行 python3 -B checks/verify_current_source.py --reference-project /absolute/path/to/EGA_v24 。源页映射、最终图检与逐页比较的证据是不同检查。源图是对读证据，成品图是版面证据。

当前项目本身保留完整可编译稿、40个已整合Dot模块和新回校证据。整库归档另有全部已恢复底本、历史与Dot原包。回校进度以PROGRESS为准，发布以实际远端为准。
