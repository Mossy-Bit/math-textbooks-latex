# 更新日志 / Changelog

本文件按日期规范记录每一次新增书目、源码完善与排版勘误。每次批次更新均配合 Git Tag（格式：`vYYYY.MM.DD`）归档，不单独发布 Release。  
This changelog records every batch of newly added books, source updates, and errata fixes by date, tagged with Git tags (`vYYYY.MM.DD`, without separate GitHub Releases).

---

## [2027-01-01] — Tag `v2027.01.01`

### Added / 新增书目（5 本）

- **[复变函数 / Complex Analysis]** 《复变函数简明教程》— 谭小江、伍胜健（北京大学出版社 2006｜230 页｜扫描 6.62 MB → 重排 **1.04 MB**，-84.3%｜源码 0.32 MB）
- **[复变函数 / Complex Analysis]** 《复变函数论（第5版）》— 钟玉泉（高等教育出版社 2021｜275 页｜扫描 72.24 MB → 重排 **1.82 MB**，-97.5%｜源码 0.65 MB）
- **[复变函数 / Complex Analysis]** 《复变函数论（第5版）学习指导书》— 钟玉泉（高等教育出版社 2022｜346 页｜扫描 87.01 MB → 重排 **2.24 MB**，-97.4%｜源码 0.56 MB）
- **[数学分析 / Mathematical Analysis]** 《数学分析（第3版）下册》— 陈纪修 等（高等教育出版社 2019｜442 页｜重排 **3.21 MB**｜源码 1.88 MB）
- **[数学分析 / Mathematical Analysis]** 《数学分析习题课讲义（第2版）下册》— 谢惠民 等（高等教育出版社 2019｜421 页｜扫描 11.34 MB → 重排 **2.21 MB**，-80.5%｜源码 0.91 MB）

### Infrastructure / 仓库规范与检索能力

- 建立按数学学科分类的目录结构（`books/<discipline>/<book>/`），成品 PDF 与清理后的可编译源码 ZIP 分开存放。
- 建立单一数据源 `books.json` 与自动化同步脚本 `scripts/sync_catalog.py`，自动维护中英文 `README` 书目总表与统计数据。
- 新增中英双语零后端交互式搜索网页 `docs/index.html`（支持 GitHub Pages）、独立版权免责声明 `DISCLAIMER.md` 及 GitHub Actions 自动校验工作流。
