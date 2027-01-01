# math-textbooks-latex

<p align="center">
  <strong>AI 辅助数学教材 XeLaTeX 高清矢量重排计划</strong><br/>
  告别百兆模糊扫描件 · 1~3 MB 无限缩放矢量 PDF · 公式可复制 / 全文可搜索 · 附完整可编译 LaTeX 源码
</p>

<p align="center">
  <a href="./README.md">简体中文</a> ·
  <a href="./README.en.md">English</a> ·
  <a href="https://mossy-bit.github.io/math-textbooks-latex/">🔍 在线书目搜索</a> ·
  <a href="./CHANGELOG.md">📋 更新日志</a> ·
  <a href="./DISCLAIMER.md">⚖️ 版权免责声明</a>
</p>

<p align="center">
  <img alt="Engine" src="https://img.shields.io/badge/Engine-XeLaTeX-008080?style=flat-square" />
  <img alt="Typesetting" src="https://img.shields.io/badge/Typesetting-AI%20Assisted%20LaTeX-6e56cf?style=flat-square" />
  <img alt="Purpose" src="https://img.shields.io/badge/Use-Non--Commercial%20Study-d97706?style=flat-square" />
</p>

---

> [!CAUTION]
> **版权与免责声明（关于原书作者与出版社）**
>
> 1. **原书版权归属**：本仓库收录教材的原始文字、定理证明、习题、插图及编排体系之**全部著作权均归原作者、译者与原出版社所有**；本仓库维护者**不主张、亦不拥有**任何原书内容的版权。
> 2. **非商业技术实验**：本项目是由 **AI 辅助实现** 的数学教材 LaTeX 矢量重排技术实验与个人学习整理记录，旨在解决传统扫描件体积过大、发虚、不可检索的问题；**严禁任何形式的商业售卖、盈利分发或非法传播**。
> 3. **请支持正版**：强烈倡议读者购买并支持原作者与出版社的正版纸质图书及官方电子书。
> 4. **AI 误差与免责**：源码经由 AI 辅助转写重排，可能存在极少量识别或排版疏漏，内容仅供个人学习参考，请以官方正版出版物为准；维护者不对任何第三方使用或再传播行为承担责任。
> 5. **版权方快速下架通道**：若原作者或出版社认为任何文件涉及权益问题，请提交 [版权方下架申请 Issue](https://github.com/Mossy-Bit/math-textbooks-latex/issues/new?template=takedown_request.yml)，核实后将在 **24～48 小时内无条件彻底删除**。完整声明见 [DISCLAIMER.md](./DISCLAIMER.md)。

---

## 🎯 项目初衷

传统数学教材电子版多为扫描影印 PDF，动辄 **50～100+ MB**，不仅占空间，而且放大模糊、无法搜索正文、无法复制公式、难以做笔记标注。

本项目尝试结合 **AI 识别转写 + XeLaTeX 矢量排版**，将经典数学教材重排为轻量化、高清锐利的原生矢量 PDF（通常仅 **1～3 MB**，较扫描件缩小 **80%～97%**），并同步公开清理后的完整 LaTeX 源码，方便学习查阅、勘误校对与个性化二次排版。

### 收录概览

<!-- STATS:START -->
| 统计项 | 当前数据 |
| :--- | :--- |
| 已收录教材 | **5 本**（覆盖 **2** 个数学方向，累计 **1,714 页**） |
| 成品 PDF 总计 | **10.52 MB**（源码包合计 **4.32 MB**） |
| 扫描件对比瘦身（4 本有对照） | 原扫描 **177.21 MB** → 矢量重排 **7.31 MB**（平均缩小 **95.9%**） |
| 最近更新时间 | `2027-01-01` |
<!-- STATS:END -->

---

## 🔍 如何快速搜索书目

本仓库提供 **3 种检索方式**，书目持续增加时也能秒速定位：

1. **🌐 在线双语交互式搜索页（推荐）**：打开 [https://mossy-bit.github.io/math-textbooks-latex/](https://mossy-bit.github.io/math-textbooks-latex/)
   - 支持按**书名（中/英）、作者、出版社、ISBN、学科标签**实时模糊搜索；
   - 支持按学科筛选、按最新收录 / 体积最小 / 瘦身比例排序，一键在线预览 PDF、下载成品 PDF 或下载 LaTeX 源码。
2. **⌨️ 本页书目总表快捷查找**：直接在当前页面按 `Ctrl + F`（macOS 为 `⌘ + F`），输入书名、作者（如 `钟玉泉`、`谢惠民`、`陈纪修`）或学科名直接跳转下载。
3. **🔎 GitHub 站内搜索与结构化索引**：在仓库页面按 `/` 键搜索关键词，或直接查看全站元数据文件 [books.json](./books.json) 与按学科组织的 `books/` 目录。

---

## 🆕 最近更新

<!-- RECENT:START -->
- **`2027-01-01`**（新增 5 本）
  - `[数学分析]` 《数学分析》（第3版 下册） — 陈纪修 等（442 页｜**3.21 MB**）
  - `[数学分析]` 《数学分析习题课讲义》（第2版 下册） — 谢惠民 等（421 页｜11.34 MB → **2.21 MB**（-80.5%））
  - `[复变函数]` 《复变函数论（第5版）学习指导书》 — 钟玉泉（346 页｜87.01 MB → **2.24 MB**（-97.4%））
  - `[复变函数]` 《复变函数论》（第5版） — 钟玉泉（275 页｜72.24 MB → **1.82 MB**（-97.5%））
  - `[复变函数]` 《复变函数简明教程》 — 谭小江、伍胜健（230 页｜6.62 MB → **1.04 MB**（-84.3%））
<!-- RECENT:END -->

完整历史变更记录请查看 [CHANGELOG.md](./CHANGELOG.md)。

---

## 📚 完整书目目录（按数学学科分类）

> 成品 PDF 与 LaTeX 源码 ZIP **分开存放**：只想阅读可直接点击预览/下载 PDF（1～3 MB），需要二次编辑或勘误再按需下载源码压缩包。原书无扫描件对照时「原扫描 / 瘦身」两栏留空显示 `—`。

<!-- CATALOG:START -->
### 数学分析（`books/mathematical-analysis/`）

| 书名与版次 | 作者 | 出版社 | 页数 | 原扫描 | 重排成品 | 瘦身 | 收录日期 | 成品 / 源码 |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| **数学分析**（第3版 下册） | 陈纪修 等 | 高等教育出版社 (2019) | 442 | — | **3.21 MB** | — | `2027-01-01` | [预览 PDF](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E9%87%8D%E6%8E%92.pdf) · [下载 PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码 ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E6%BA%90%E7%A0%81.zip) (1.88 MB) |
| **数学分析习题课讲义**（第2版 下册） | 谢惠民 等 | 高等教育出版社 (2019) | 421 | 11.34 MB | **2.21 MB** | -80.5% | `2027-01-01` | [预览 PDF](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [下载 PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码 ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E6%BA%90%E7%A0%81.zip) (0.91 MB) |

### 复变函数（`books/complex-analysis/`）

| 书名与版次 | 作者 | 出版社 | 页数 | 原扫描 | 重排成品 | 瘦身 | 收录日期 | 成品 / 源码 |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| **复变函数简明教程** | 谭小江、伍胜健 | 北京大学出版社 (2006) | 230 | 6.62 MB | **1.04 MB** | -84.3% | `2027-01-01` | [预览 PDF](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E9%87%8D%E6%8E%92.pdf) · [下载 PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码 ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E6%BA%90%E7%A0%81.zip) (0.32 MB) |
| **复变函数论**（第5版） | 钟玉泉 | 高等教育出版社 (2021) | 275 | 72.24 MB | **1.82 MB** | -97.5% | `2027-01-01` | [预览 PDF](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [下载 PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码 ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E6%BA%90%E7%A0%81.zip) (0.65 MB) |
| **复变函数论（第5版）学习指导书** | 钟玉泉 | 高等教育出版社 (2022) | 346 | 87.01 MB | **2.24 MB** | -97.4% | `2027-01-01` | [预览 PDF](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [下载 PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [源码 ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E6%BA%90%E7%A0%81.zip) (0.56 MB) |
<!-- CATALOG:END -->

---

## 🛠️ 源码包规范与本地编译

为了避免数千个按页拆分的零散 `.tex` 文件导致仓库臃肿且无法单本下载，每本书的源码均已剔除 `.aux` / `.log` / `.synctex.gz` 等构建缓存，统一规范为 `<书名>_LaTeX源码.zip`：

```text
<规范书名>_LaTeX源码/
├── main.tex            # 统一编译入口
├── preamble.tex        # 版式与宏包配置（或 layout.tex）
├── build.py            # 一键构建脚本（默认输出 <规范书名>_LaTeX重排.pdf）
├── README.md           # 该书所需字体与编译说明
├── pages/              # 按页拆分的正文 .tex 源码
└── figures/ or assets/ # TikZ 矢量插图或封面素材
```

解压任意源码包后，安装 **TeX Live（含 XeLaTeX）** 及包内 `README.md` 列出字体，执行：

```bash
python build.py
# 或直接运行两遍 XeLaTeX：
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

---

## 🗂️ 仓库结构与后续更新维护规范

```text
math-textbooks-latex/
├── README.md / README.en.md     # 中英双语主页（书目表由脚本自动同步）
├── DISCLAIMER.md                # 独立中英双语版权与免责声明
├── CHANGELOG.md                 # 按日期记录的新增书目与勘误日志
├── books.json                   # 全站唯一元数据清单（驱动 README 与搜索网页）
├── docs/                        # GitHub Pages 双语交互式书目搜索站点
│   ├── index.html
│   └── books.json               # 由 sync_catalog.py 自动同步
├── scripts/
│   └── sync_catalog.py          # 一键校验与同步 README / docs/books.json
└── books/                       # 按数学学科分类（仅存成品 PDF 与源码 ZIP，严禁扫描件）
    ├── mathematical-analysis/   # 数学分析
    └── complex-analysis/        # 复变函数
```

### 日后新增或修订书目的统一流程

1. 按 `<书名>（第X版）[册别]-<作者>` 规范重命名成品 PDF（`_LaTeX重排.pdf`）与清理后的源码包（`_LaTeX源码.zip`），放入 `books/<学科>/<规范书名>/`。
2. 在 [books.json](./books.json) 追加或更新元数据（记录 `added_at` / `updated_at` 日期）。
3. 运行 `python scripts/sync_catalog.py` 自动刷新 `README.md`、`README.en.md` 和 `docs/books.json`。
4. 在 [CHANGELOG.md](./CHANGELOG.md) 按日期（`## [YYYY-MM-DD]`）记录新增或勘误书目，按规范提交（如 `books(complex-analysis): add ...`）并推送日期 **Git Tag**（如 `v2027.01.01`，不单独发 Release）。

---

## 🤝 勘误反馈

由于教材由 AI 辅助转写重排，如你在阅读中发现公式符号、页码或排版细节有误，欢迎提交 [排版勘误 Issue](https://github.com/Mossy-Bit/math-textbooks-latex/issues/new?template=errata_report.yml) 或发起 Pull Request 共同完善。
