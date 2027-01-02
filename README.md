<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img alt="math-textbooks-latex" src="./assets/banner-light.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="./README.md">简体中文</a> &ensp;·&ensp;
  <a href="./README.en.md">English</a> &ensp;·&ensp;
  <a href="https://mossy-bit.github.io/math-textbooks-latex/">在线目录检索</a> &ensp;·&ensp;
  <a href="https://github.com/Mossy-Bit/math-textbooks-latex/tags">Tags 更新记录</a> &ensp;·&ensp;
  <a href="./CHANGELOG.md">Changelog</a> &ensp;·&ensp;
  <a href="./DISCLAIMER.md">版权与免责声明</a>
</p>

---

本仓库是一项由 **AI 辅助实现**的数学教材 **XeLaTeX 矢量重排**长期整理计划，旨在将经典数学教材整理为轻量、清晰、全文可检索、公式可复制的原生矢量 PDF，并附带清理后的完整可编译 LaTeX 源码，供个人学习与排版校对参考。

## § 1 版权与免责声明

> [!CAUTION]
> **关于原书著作权与免责的重要说明**
>
> 1. **原书版权归属**：本仓库收录教材的原始文字、定理证明、例题习题、插图及编排体系之**全部著作权与版权均归原作者、译者及原出版社所有**。仓库维护者**不主张、亦不拥有**原书内容的任何版权。
> 2. **非商业性质**：本项目仅系个人非商业性的 **AI + LaTeX 矢量排版技术实验与学习整理记录**，严禁用于任何形式的商业售卖、盈利分发或非法传播。
> 3. **支持正版**：请读者购买并支持原作者与出版社的正版纸质图书及官方电子书。
> 4. **AI 重排误差与免责**：源码经由 AI 辅助转写与重排，虽经校核仍可能存在极少量符号或版式偏差，请以正版出版物为准；维护者不对任何第三方使用或再传播行为承担责任。
> 5. **版权方下架通道**：若原作者或出版社认为本仓库中任意文件涉及权益问题，请提交 [版权方下架申请](https://github.com/Mossy-Bit/math-textbooks-latex/issues/new?template=takedown_request.yml)，核实后将在 **24～48 小时内无条件彻底删除**。完整声明见 [DISCLAIMER.md](./DISCLAIMER.md)。

---

## § 2 检索方式

本仓库提供以下三种定位书目的方式：

1. **在线双语检索页**：访问 [https://mossy-bit.github.io/math-textbooks-latex/](https://mossy-bit.github.io/math-textbooks-latex/)，按「一级数学门类 → 二级学科方向」目录树筛选，支持按中英文书名、作者、出版社、ISBN 与关键词实时搜索、切换卡片或表格视图，并直达 PDF 预览、下载与源码包。
2. **本页目录检索**：在当前页面按 `Ctrl + F`（macOS 为 `⌘ + F`），输入书名、作者或学科名直接跳转对应条目。
3. **GitHub 站内检索与结构化索引**：在仓库页面按 `/` 键检索全库，或直接查阅元数据文件 [books.json](./books.json) 及按学科划分的 `books/` 目录。

---

## § 3 书目总览

### 3.1 收录统计

<!-- STATS:START -->
| 统计项 | 当前数据 |
| :--- | :--- |
| 已收录书目 | **6 本**（覆盖 **2** 个数学方向，累计 **2,156 页**） |
| 成品 PDF 总计 | **12.72 MB** |
| LaTeX 源码包总计 | **5.04 MB** |
| 最近更新日期 | `2027-01-02` |
<!-- STATS:END -->

### 3.2 最近收录记录

每次批次更新均在 [Tags 页面](https://github.com/Mossy-Bit/math-textbooks-latex/tags) 以带注释的日期标签（`vYYYY.MM.DD`，点击标签旁 `···` 可直接展开书目明细）与 [CHANGELOG.md](./CHANGELOG.md) 同步留档：

<!-- RECENT:START -->
- **`2027-01-02`** · Tag [`v2027.01.02`](https://github.com/Mossy-Bit/math-textbooks-latex/tags)（新增 1 本）
  - `[数学分析]` 《数学分析习题课讲义》（第2版 上册） — 谢惠民 等（442 页 · PDF 2.20 MB · 源码 0.72 MB）
- **`2027-01-01`** · Tag [`v2027.01.01`](https://github.com/Mossy-Bit/math-textbooks-latex/tags)（新增 5 本）
  - `[数学分析]` 《数学分析》（第3版 下册） — 陈纪修 等（442 页 · PDF 3.21 MB · 源码 1.88 MB）
  - `[数学分析]` 《数学分析习题课讲义》（第2版 下册） — 谢惠民 等（421 页 · PDF 2.21 MB · 源码 0.91 MB）
  - `[复变函数]` 《复变函数论（第5版）学习指导书》 — 钟玉泉（346 页 · PDF 2.24 MB · 源码 0.56 MB）
  - `[复变函数]` 《复变函数论》（第5版） — 钟玉泉（275 页 · PDF 1.82 MB · 源码 0.65 MB）
  - `[复变函数]` 《复变函数简明教程》 — 谭小江、伍胜健（230 页 · PDF 1.04 MB · 源码 0.32 MB）
<!-- RECENT:END -->

### 3.3 分类目录

> 成品矢量 PDF 与 LaTeX 源码 ZIP **分开存放**：仅需阅读可直接预览或下载 PDF；需要局部修正公式或调整版式时按需下载源码包即可。

<!-- CATALOG:START -->
### ∫ 分析学 / Analysis

#### 数学分析（`books/mathematical-analysis/`）

| 书名与版次 | 作者 | 出版社 | 页数 | PDF 体积 | 源码体积 | 收录日期 | 获取 |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| **数学分析**（第3版 下册） | 陈纪修 等 | 高等教育出版社 (2019) | 442 | 3.21 MB | 1.88 MB | `2027-01-01` | [预览](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E6%BA%90%E7%A0%81.zip) |
| **数学分析习题课讲义**（第2版 上册） | 谢惠民 等 | 高等教育出版社 (2018) | 442 | 2.20 MB | 0.72 MB | `2027-01-02` | [预览](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8A%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8A%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8A%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8A%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8A%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8A%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E6%BA%90%E7%A0%81.zip) |
| **数学分析习题课讲义**（第2版 下册） | 谢惠民 等 | 高等教育出版社 (2019) | 421 | 2.21 MB | 0.91 MB | `2027-01-01` | [预览](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E6%BA%90%E7%A0%81.zip) |

#### 复变函数（`books/complex-analysis/`）

| 书名与版次 | 作者 | 出版社 | 页数 | PDF 体积 | 源码体积 | 收录日期 | 获取 |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| **复变函数简明教程** | 谭小江、伍胜健 | 北京大学出版社 (2006) | 230 | 1.04 MB | 0.32 MB | `2027-01-01` | [预览](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E6%BA%90%E7%A0%81.zip) |
| **复变函数论**（第5版） | 钟玉泉 | 高等教育出版社 (2021) | 275 | 1.82 MB | 0.65 MB | `2027-01-01` | [预览](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E6%BA%90%E7%A0%81.zip) |
| **复变函数论（第5版）学习指导书** | 钟玉泉 | 高等教育出版社 (2022) | 346 | 2.24 MB | 0.56 MB | `2027-01-01` | [预览](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E6%BA%90%E7%A0%81.zip) |
<!-- CATALOG:END -->

---

## § 4 源码结构与本地编译

单本教材通常由数百个按页拆分的 `.tex` 文件及 TikZ 矢量插图构成。为便于单本获取并保持仓库整洁，每套源码均已剔除 `.aux`、`.log`、`.synctex.gz` 等编译缓存，统一封装为 `<规范书名>_LaTeX源码.zip`：

```text
<规范书名>_LaTeX源码/
├── main.tex            # 编译主入口
├── preamble.tex        # 导言区与版式定义（或 layout.tex）
├── build.py            # 构建脚本（默认输出 <规范书名>_LaTeX重排.pdf）
├── README.md           # 所需字体与编译说明
├── pages/              # 按页拆分的正文 .tex 源码
└── figures/ or assets/ # TikZ 矢量插图或封面素材
```

安装 **TeX Live（含 XeLaTeX）** 及对应源码包 `README.md` 所列字体后，解压执行：

```bash
python build.py
# 或直接编译两遍 XeLaTeX：
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

---

## § 5 维护与标签记录规范

```text
math-textbooks-latex/
├── README.md / README.en.md     # 中英双语主页（书目与统计由脚本自动同步）
├── DISCLAIMER.md                # 独立中英双语版权与免责声明
├── CHANGELOG.md                 # 日期制更新日志
├── books.json                   # 全站唯一书目元数据（含一级门类与二级学科定义）
├── docs/                        # GitHub Pages 双语检索页（index.html + 同步 books.json）
├── scripts/sync_catalog.py      # 目录同步、完整性校验与 Git Tag 注释生成
└── books/<discipline>/<book>/   # 仅存放成品 PDF 与清理后源码 ZIP
```

日后新增或修订书目的统一流程：

1. 将规范命名的 `<规范书名>_LaTeX重排.pdf` 与 `<规范书名>_LaTeX源码.zip` 放入 `books/<discipline>/<规范书名>/`；
2. 在 [books.json](./books.json) 追加或更新书目记录（标注 `added_at` / `updated_at`）；
3. 执行 `python scripts/sync_catalog.py` 同步 `README.md`、`README.en.md` 与 `docs/books.json`，并更新 [CHANGELOG.md](./CHANGELOG.md)；
4. 提交后用 `python scripts/sync_catalog.py --tag-message YYYY-MM-DD` 生成规范注释，打日期 **Annotated Tag**（`vYYYY.MM.DD`，不单独发布 Release）并推送，使 [Tags 页面](https://github.com/Mossy-Bit/math-textbooks-latex/tags) 直接保留每次新增书目的完整记录。

如在阅读中发现 **AI 识别或 LaTeX 转换过程中引入的误差**（即重排版与原书不一致之处，如符号误识、漏字或排版错位），欢迎提交 [勘误反馈](https://github.com/Mossy-Bit/math-textbooks-latex/issues/new?template=errata_report.yml)；**原书本身存在的印刷笔误或学术勘误不在处理范围内**（本项目以忠实还原原书为准）。

<p align="right">∎</p>
