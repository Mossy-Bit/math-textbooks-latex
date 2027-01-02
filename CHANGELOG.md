# 更新日志 / Changelog

本文件按日期规范记录每次新增书目与排版修订，并同步写入对应日期的 **Git Annotated Tag**（格式：`vYYYY.MM.DD`，可在仓库 [Tags 页面](https://github.com/Mossy-Bit/math-textbooks-latex/tags) 点击标签旁的 `···` 直接展开查看，不单独发布 Release）。

This changelog records each batch of newly added titles and typesetting fixes by date, mirrored in the corresponding **Git Annotated Tag** (`vYYYY.MM.DD`, expandable directly on the [Tags page](https://github.com/Mossy-Bit/math-textbooks-latex/tags) without separate Releases).

---

## [2027-01-02] — Tag `v2027.01.02`

### 新增书目 / Added（1 本）

- **[数学分析 / Mathematical Analysis]** 《数学分析习题课讲义（第2版）上册》— 谢惠民 等（高等教育出版社 2018 · 442 页 · PDF 2.20 MB · 源码 0.72 MB）

### 优化与调整 / Changed

- 移除中英文书目表与在线检索页的 PDF 在线预览按钮（GitHub 无法稳定渲染大页数矢量 PDF），统一改为直接下载成品 PDF 与源码 ZIP。
- 明确勘误受理范围：仅受理 AI 识别与 LaTeX 转换过程中引入的与原书不符的误差，原书本身错误照录不改。

---

## [2027-01-01] — Tag `v2027.01.01`

### 新增书目 / Added（5 本）

- **[数学分析 / Mathematical Analysis]** 《数学分析（第3版）下册》— 陈纪修 等（高等教育出版社 2019 · 442 页 · PDF 3.21 MB · 源码 1.88 MB）
- **[数学分析 / Mathematical Analysis]** 《数学分析习题课讲义（第2版）下册》— 谢惠民 等（高等教育出版社 2019 · 421 页 · PDF 2.21 MB · 源码 0.91 MB）
- **[复变函数 / Complex Analysis]** 《复变函数简明教程》— 谭小江、伍胜健（北京大学出版社 2006 · 230 页 · PDF 1.04 MB · 源码 0.32 MB）
- **[复变函数 / Complex Analysis]** 《复变函数论（第5版）》— 钟玉泉（高等教育出版社 2021 · 275 页 · PDF 1.82 MB · 源码 0.65 MB）
- **[复变函数 / Complex Analysis]** 《复变函数论（第5版）学习指导书》— 钟玉泉（高等教育出版社 2022 · 346 页 · PDF 2.24 MB · 源码 0.56 MB）

### 仓库结构 / Infrastructure

- 建立二级数学学科分类索引（`一级门类 → 二级方向`），成品 PDF 与清理后的可编译源码 ZIP 分开存放于 `books/<discipline>/<book>/`。
- 建立单一元数据文件 `books.json` 与同步脚本 `scripts/sync_catalog.py`（含 `--tag-message` 标签记录生成与 `--check` CI 校验）。
- 新增双语检索站点 `docs/index.html`、版权免责声明 `DISCLAIMER.md` 及勘误/下架 Issue 模板。
