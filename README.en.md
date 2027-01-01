# math-textbooks-latex

<p align="center">
  <strong>AI-Assisted XeLaTeX Vector Typesetting Project for Mathematics Textbooks</strong><br/>
  Replace 50–100 MB Blurry Scans · Crisp 1–3 MB Vector PDFs · Searchable Text &amp; Copyable Math · Full Compilable LaTeX Sources
</p>

<p align="center">
  <a href="./README.md">简体中文</a> ·
  <a href="./README.en.md">English</a> ·
  <a href="https://mossy-bit.github.io/math-textbooks-latex/">🔍 Live Book Search</a> ·
  <a href="./CHANGELOG.md">📋 Changelog</a> ·
  <a href="./DISCLAIMER.md">⚖️ Copyright &amp; Disclaimer</a>
</p>

<p align="center">
  <img alt="Engine" src="https://img.shields.io/badge/Engine-XeLaTeX-008080?style=flat-square" />
  <img alt="Typesetting" src="https://img.shields.io/badge/Typesetting-AI%20Assisted%20LaTeX-6e56cf?style=flat-square" />
  <img alt="Purpose" src="https://img.shields.io/badge/Use-Non--Commercial%20Study-d97706?style=flat-square" />
</p>

---

> [!CAUTION]
> **Copyright & Disclaimer (Regarding Original Authors & Publishers)**
>
> 1. **Original Copyright Ownership**: All copyrights to the original textbook contents—including text, proofs, exercises, illustrations, and editorial structure—**belong exclusively to their original authors, editors, and publishers**. The maintainer of this repository **claims zero copyright ownership** over any original textbook content.
> 2. **Non-Commercial Technical Experiment**: This project is a personal, non-commercial **AI-assisted LaTeX vector typesetting experiment and study archive** created to explore replacing bulky, blurry scanned PDFs with lightweight, sharp, searchable vector documents. **Any commercial use, resale, or paid redistribution is strictly prohibited.**
> 3. **Support Official Editions**: Readers are strongly encouraged to purchase and support official print or digital editions from the original authors and publishers.
> 4. **AI Accuracy & No Liability**: Because sources are transcribed and typeset with AI assistance, minor symbol or formatting discrepancies may remain; always refer to official published editions as authoritative. The maintainer assumes no liability for third-party usage or redistribution.
> 5. **Rights-Holder Takedown Policy**: If you are an author or publisher and wish to have any material removed, please open a [Rights-Holder Takedown Request Issue](https://github.com/Mossy-Bit/math-textbooks-latex/issues/new?template=takedown_request.yml). Verified requests are honored with **permanent removal within 24–48 hours**. Full notice in [DISCLAIMER.md](./DISCLAIMER.md).

---

## 🎯 Motivation

Most circulated digital copies of classic mathematics textbooks are bulky image scans (**50–100+ MB**) that blur on zoom, lack searchable text, and cannot have formulas copied.

This project uses **AI-assisted transcription + XeLaTeX vector typesetting** to rebuild textbooks into crisp, infinitely scalable native PDFs (typically **1–3 MB**, **80%–97% smaller** than scans) alongside cleaned, compilable LaTeX source bundles for study and errata fixes.

### Collection Overview

<!-- STATS:START -->
| Metric | Current Value |
| :--- | :--- |
| Textbooks Indexed | **5 books** across **2** disciplines (**1,714 pages** total) |
| Total Typeset PDF Size | **10.52 MB** (LaTeX source archives: **4.32 MB**) |
| Size Reduction (4 books with scan baseline) | Scans **177.21 MB** → Vector LaTeX **7.31 MB** (**-95.9%**) |
| Last Updated | `2027-01-01` |
<!-- STATS:END -->

---

## 🔍 How to Search

This repository provides **3 ways** to locate any book quickly as the library grows:

1. **🌐 Interactive Bilingual Search Web App (Recommended)**: Visit [https://mossy-bit.github.io/math-textbooks-latex/](https://mossy-bit.github.io/math-textbooks-latex/)
   - Instant fuzzy search by **title (ZH/EN), author, publisher, ISBN, or topic tags**;
   - Filter by mathematical discipline, sort by newest / smallest / highest compression ratio, and open PDF previews or direct downloads in one click.
2. **⌨️ In-Page Catalog Search**: Press `Ctrl + F` (`⌘ + F` on macOS) right here on `README.en.md` or `README.md` to jump to any title, author, or discipline.
3. **🔎 GitHub Search & Structured Index**: Press `/` anywhere in this repository to search across [books.json](./books.json) and the categorized `books/` folders.

---

## 🆕 Recent Updates

<!-- RECENT:START -->
- **`2027-01-01`** (5 added)
  - `[Mathematical Analysis]` **Mathematical Analysis** (3rd Ed., Vol. 2) (*数学分析*) — Chen Jixiu et al. (442 pp. | **3.21 MB**)
  - `[Mathematical Analysis]` **Lecture Notes on Exercises in Mathematical Analysis** (2nd Ed., Vol. 2) (*数学分析习题课讲义*) — Xie Huimin et al. (421 pp. | 11.34 MB → **2.21 MB** (-80.5%))
  - `[Complex Analysis]` **Study Guide to Theory of Functions of a Complex Variable** (5th Ed.) (*复变函数论（第5版）学习指导书*) — Zhong Yuquan (346 pp. | 87.01 MB → **2.24 MB** (-97.4%))
  - `[Complex Analysis]` **Theory of Functions of a Complex Variable** (5th Ed.) (*复变函数论*) — Zhong Yuquan (275 pp. | 72.24 MB → **1.82 MB** (-97.5%))
  - `[Complex Analysis]` **Concise Course in Functions of a Complex Variable** (*复变函数简明教程*) — Tan Xiaojiang, Wu Shengjian (230 pp. | 6.62 MB → **1.04 MB** (-84.3%))
<!-- RECENT:END -->

See [CHANGELOG.md](./CHANGELOG.md) for the complete chronological history.

---

## 📚 Complete Catalog by Discipline

> Finished PDFs and LaTeX source ZIPs are **stored separately**: readers can preview or download just the 1–3 MB PDF, while contributors editing typos can grab only the compact source ZIP. Where no baseline scan exists, the Scan / Saved columns are intentionally left blank (`—`).

<!-- CATALOG:START -->
### Mathematical Analysis (`books/mathematical-analysis/`)

| Title & Edition | Author | Publisher | Pages | Scan | LaTeX PDF | Saved | Added | Downloads |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| **Mathematical Analysis** (3rd Ed., Vol. 2)<br/><sub>数学分析</sub> | Chen Jixiu et al. | Higher Education Press (2019) | 442 | — | **3.21 MB** | — | `2027-01-01` | [Preview](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E9%87%8D%E6%8E%92.pdf) · [Source ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%EF%BC%88%E7%AC%AC3%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E9%99%88%E7%BA%AA%E4%BF%AE_LaTeX%E6%BA%90%E7%A0%81.zip) (1.88 MB) |
| **Lecture Notes on Exercises in Mathematical Analysis** (2nd Ed., Vol. 2)<br/><sub>数学分析习题课讲义</sub> | Xie Huimin et al. | Higher Education Press (2019) | 421 | 11.34 MB | **2.21 MB** | -80.5% | `2027-01-01` | [Preview](./books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E9%87%8D%E6%8E%92.pdf) · [Source ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/mathematical-analysis/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91/%E6%95%B0%E5%AD%A6%E5%88%86%E6%9E%90%E4%B9%A0%E9%A2%98%E8%AF%BE%E8%AE%B2%E4%B9%89%EF%BC%88%E7%AC%AC2%E7%89%88%EF%BC%89%E4%B8%8B%E5%86%8C-%E8%B0%A2%E6%83%A0%E6%B0%91_LaTeX%E6%BA%90%E7%A0%81.zip) (0.91 MB) |

### Complex Analysis (`books/complex-analysis/`)

| Title & Edition | Author | Publisher | Pages | Scan | LaTeX PDF | Saved | Added | Downloads |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| **Concise Course in Functions of a Complex Variable**<br/><sub>复变函数简明教程</sub> | Tan Xiaojiang, Wu Shengjian | Peking University Press (2006) | 230 | 6.62 MB | **1.04 MB** | -84.3% | `2027-01-01` | [Preview](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E9%87%8D%E6%8E%92.pdf) · [Source ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E7%AE%80%E6%98%8E%E6%95%99%E7%A8%8B-%E8%B0%AD%E5%B0%8F%E6%B1%9F_LaTeX%E6%BA%90%E7%A0%81.zip) (0.32 MB) |
| **Theory of Functions of a Complex Variable** (5th Ed.)<br/><sub>复变函数论</sub> | Zhong Yuquan | Higher Education Press (2021) | 275 | 72.24 MB | **1.82 MB** | -97.5% | `2027-01-01` | [Preview](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [Source ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E6%BA%90%E7%A0%81.zip) (0.65 MB) |
| **Study Guide to Theory of Functions of a Complex Variable** (5th Ed.)<br/><sub>复变函数论（第5版）学习指导书</sub> | Zhong Yuquan | Higher Education Press (2022) | 346 | 87.01 MB | **2.24 MB** | -97.4% | `2027-01-01` | [Preview](./books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [PDF](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E9%87%8D%E6%8E%92.pdf) · [Source ZIP](https://github.com/Mossy-Bit/math-textbooks-latex/raw/main/books/complex-analysis/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89/%E5%A4%8D%E5%8F%98%E5%87%BD%E6%95%B0%E8%AE%BA%EF%BC%88%E7%AC%AC5%E7%89%88%EF%BC%89%E5%AD%A6%E4%B9%A0%E6%8C%87%E5%AF%BC%E4%B9%A6-%E9%92%9F%E7%8E%89%E6%B3%89_LaTeX%E6%BA%90%E7%A0%81.zip) (0.56 MB) |
<!-- CATALOG:END -->

---

## 🛠️ Source Archive Format & Local Build

Because each textbook consists of 270–470 per-page `.tex` files and vector TikZ figures, build caches (`.aux`, `.log`, `.synctex.gz`, duplicate `main.pdf`) are stripped and each complete project is packaged uniformly as `<StandardBookName>_LaTeX源码.zip`:

```text
<StandardBookName>_LaTeX源码/
├── main.tex            # Uniform XeLaTeX entry point
├── preamble.tex        # Typography & package setup (or layout.tex)
├── build.py            # One-command builder (outputs <StandardBookName>_LaTeX重排.pdf)
├── README.md           # Bilingual font & build guide
├── pages/              # Per-page editable .tex sources
└── figures/ or assets/ # TikZ vector figures or cover assets
```

After extracting a source archive (requires **TeX Live / XeLaTeX** and the fonts listed in its `README.md`):

```bash
python build.py
# Or compile directly with XeLaTeX twice:
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

---

## 🗂️ Repository Layout & Maintenance Workflow

```text
math-textbooks-latex/
├── README.md / README.en.md     # Bilingual homepages (tables synced automatically)
├── DISCLAIMER.md                # Full bilingual copyright & disclaimer notice
├── CHANGELOG.md                 # Date-based log of added books & errata fixes
├── books.json                   # Single source of truth driving READMEs & web search
├── docs/                        # GitHub Pages bilingual search web app
│   ├── index.html
│   └── books.json               # Auto-synced by sync_catalog.py
├── scripts/
│   └── sync_catalog.py          # Validates archives & syncs READMEs / docs/books.json
└── books/                       # Categorized by discipline (PDF + source ZIP only; never scans)
    ├── mathematical-analysis/
    └── complex-analysis/
```

### Standard Update Process

1. Place the standardized `_LaTeX重排.pdf` and cleaned `_LaTeX源码.zip` under `books/<discipline>/<StandardBookName>/`.
2. Add or update its metadata record in [books.json](./books.json) with `added_at` / `updated_at`.
3. Run `python scripts/sync_catalog.py` to refresh `README.md`, `README.en.md`, and `docs/books.json`.
4. Log the batch in [CHANGELOG.md](./CHANGELOG.md) under `## [YYYY-MM-DD]`, commit using conventional messages (`books(<discipline>): add ...`), and push a date **Git Tag** (`vYYYY.MM.DD`, without separate GitHub Releases).

---

## 🤝 Errata & Feedback

Because textbooks are transcribed and typeset with AI assistance, if you spot a symbol typo or layout glitch, please open an [Errata Report Issue](https://github.com/Mossy-Bit/math-textbooks-latex/issues/new?template=errata_report.yml) or submit a Pull Request.
