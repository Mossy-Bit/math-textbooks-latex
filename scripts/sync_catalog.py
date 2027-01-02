#!/usr/bin/env python3
"""Sync README.md, README.en.md, and docs/books.json from books.json,
and generate standardized multi-line Git Tag annotation messages.

Usage:
  python scripts/sync_catalog.py                       # Update READMEs & docs/books.json
  python scripts/sync_catalog.py --check               # Validate repo & sync state (CI)
  python scripts/sync_catalog.py --tag-message YYYY-MM-DD  # Print annotated Git Tag message
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS_JSON = ROOT / "books.json"
DOCS_BOOKS_JSON = ROOT / "docs" / "books.json"
README_ZH = ROOT / "README.md"
README_EN = ROOT / "README.en.md"


def quote_rel_path(rel: str) -> str:
    return "/".join(urllib.parse.quote(seg, safe="-_.~") for seg in rel.split("/"))


def validate_repo(data: dict) -> list[str]:
    errors: list[str] = []

    # 1. Strictly prevent original scans from entering repository
    for p in ROOT.rglob("*.pdf"):
        if "_原版扫描" in p.name or "（源）" in p.name:
            errors.append(f"Forbidden scanned PDF found in repo: {p.relative_to(ROOT)}")

    # 2. Validate groups, categories, and books
    group_ids = {g["id"] for g in data.get("groups", [])}
    cat_ids = set()
    for c in data.get("categories", []):
        cat_ids.add(c["id"])
        if c.get("group") not in group_ids:
            errors.append(f"Category '{c['id']}' references unknown group '{c.get('group')}'")

    seen_ids: set[str] = set()
    for b in data.get("books", []):
        bid = b.get("id", "<missing>")
        if bid in seen_ids:
            errors.append(f"Duplicate book id: {bid}")
        seen_ids.add(bid)

        if "original_size_mb" in b:
            errors.append(f"Field 'original_size_mb' should not appear in books.json ({bid})")

        if b.get("category") not in cat_ids:
            errors.append(f"Unknown category '{b.get('category')}' for book '{bid}'")

        pdf_p = ROOT / b["pdf_path"]
        src_p = ROOT / b["source_path"]
        if not pdf_p.is_file():
            errors.append(f"Missing PDF file: {b['pdf_path']}")
        else:
            actual_mb = round(pdf_p.stat().st_size / 1048576, 2)
            if abs(actual_mb - float(b["typeset_size_mb"])) > 0.05:
                errors.append(
                    f"PDF size mismatch for {bid}: books.json={b['typeset_size_mb']} MB, actual={actual_mb} MB"
                )

        if not src_p.is_file():
            errors.append(f"Missing source ZIP: {b['source_path']}")
        else:
            actual_src_mb = round(src_p.stat().st_size / 1048576, 2)
            if abs(actual_src_mb - float(b["source_size_mb"])) > 0.05:
                errors.append(
                    f"Source ZIP size mismatch for {bid}: books.json={b['source_size_mb']} MB, actual={actual_src_mb} MB"
                )
            try:
                with zipfile.ZipFile(src_p, "r") as zf:
                    bad = zf.testzip()
                    if bad is not None:
                        errors.append(f"Corrupted ZIP entry {bad} in {b['source_path']}")
                    names = zf.namelist()
                    if not any(n.endswith("/main.tex") or n == "main.tex" for n in names):
                        errors.append(f"Source ZIP missing main.tex: {b['source_path']}")
            except Exception as exc:
                errors.append(f"Invalid ZIP {b['source_path']}: {exc}")

    return errors


def render_stats(data: dict, lang: str) -> str:
    books = data["books"]
    total_books = len(books)
    total_cats = len({b["category"] for b in books})
    total_pages = sum(b["pages"] for b in books)
    total_typeset = sum(b["typeset_size_mb"] for b in books)
    total_source = sum(b["source_size_mb"] for b in books)

    if lang == "zh":
        return (
            "| 统计项 | 当前数据 |\n"
            "| :--- | :--- |\n"
            f"| 已收录书目 | **{total_books} 本**（覆盖 **{total_cats}** 个数学方向，累计 **{total_pages:,} 页**） |\n"
            f"| 成品 PDF 总计 | **{total_typeset:.2f} MB** |\n"
            f"| LaTeX 源码包总计 | **{total_source:.2f} MB** |\n"
            f"| 最近更新日期 | `{data['updated_at']}` |"
        )
    return (
        "| Metric | Current Value |\n"
        "| :--- | :--- |\n"
        f"| Indexed Titles | **{total_books} books** across **{total_cats}** sub-disciplines (**{total_pages:,} pages**) |\n"
        f"| Total PDF Size | **{total_typeset:.2f} MB** |\n"
        f"| Total LaTeX Source Archives | **{total_source:.2f} MB** |\n"
        f"| Last Updated | `{data['updated_at']}` |"
    )


def render_recent(data: dict, lang: str) -> str:
    by_date: dict[str, list[dict]] = {}
    for b in sorted(data["books"], key=lambda x: (x["added_at"], x["category"], x["std_name"]), reverse=True):
        by_date.setdefault(b["added_at"], []).append(b)
    cat_map = {c["id"]: c for c in data["categories"]}
    lines: list[str] = []
    for dt in sorted(by_date.keys(), reverse=True)[:5]:
        items = by_date[dt]
        tag_name = f"v{dt.replace('-', '.')}"
        if lang == "zh":
            lines.append(f"- **`{dt}`** · Tag [`{tag_name}`](https://github.com/{data['repository']}/tags)（新增 {len(items)} 本）")
            for b in items:
                cat_label = cat_map[b["category"]]["name_zh"]
                ed = f"（{b['edition']}）" if b.get("edition") and f"（{b['edition']}）" not in b["title"] else ""
                lines.append(
                    f"  - `[{cat_label}]` 《{b['title']}》{ed} — {b['author']}（{b['pages']} 页 · PDF {b['typeset_size_mb']:.2f} MB · 源码 {b['source_size_mb']:.2f} MB）"
                )
        else:
            lines.append(f"- **`{dt}`** · Tag [`{tag_name}`](https://github.com/{data['repository']}/tags) ({len(items)} added)")
            for b in items:
                cat_label = cat_map[b["category"]]["name_en"]
                ed = f" ({b['edition_en']})" if b.get("edition_en") else ""
                lines.append(
                    f"  - `[{cat_label}]` **{b['title_en']}**{ed} (*{b['title']}*) — {b['author_en']} ({b['pages']} pp. · PDF {b['typeset_size_mb']:.2f} MB · TeX {b['source_size_mb']:.2f} MB)"
                )
    return "\n".join(lines)


def render_catalog(data: dict, lang: str) -> str:
    repo = data["repository"]
    branch = data["default_branch"]
    groups = sorted(data["groups"], key=lambda g: g.get("order", 99))
    cats = sorted(data["categories"], key=lambda c: c.get("order", 99))
    sections: list[str] = []

    for grp in groups:
        grp_cats = [c for c in cats if c["group"] == grp["id"]]
        populated = [c for c in grp_cats if any(b["category"] == c["id"] for b in data["books"])]
        if not populated:
            continue

        if lang == "zh":
            sections.append(f"### {grp['symbol']} {grp['name_zh']} / {grp['name_en']}\n")
        else:
            sections.append(f"### {grp['symbol']} {grp['name_en']}\n")

        for cat in populated:
            cat_books = [b for b in data["books"] if b["category"] == cat["id"]]
            if lang == "zh":
                sections.append(f"#### {cat['name_zh']}（`books/{cat['id']}/`）\n")
                sections.append("| 书名与版次 | 作者 | 出版社 | 页数 | PDF 体积 | 源码体积 | 收录日期 | 获取 |")
                sections.append("| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |")
                for b in cat_books:
                    pdf_raw = f"https://github.com/{repo}/raw/{branch}/{quote_rel_path(b['pdf_path'])}"
                    src_raw = f"https://github.com/{repo}/raw/{branch}/{quote_rel_path(b['source_path'])}"
                    ed = f"（{b['edition']}）" if b.get("edition") and f"（{b['edition']}）" not in b["title"] else ""
                    title_col = f"**{b['title']}**{ed}"
                    pub_col = f"{b['publisher']} ({b['publish_year']})"
                    links = f"[下载 PDF]({pdf_raw}) · [源码 ZIP]({src_raw})"
                    sections.append(
                        f"| {title_col} | {b['author']} | {pub_col} | {b['pages']} | "
                        f"{b['typeset_size_mb']:.2f} MB | {b['source_size_mb']:.2f} MB | `{b['added_at']}` | {links} |"
                    )
                sections.append("")
            else:
                sections.append(f"#### {cat['name_en']} (`books/{cat['id']}/`)\n")
                sections.append("| Title & Edition | Author | Publisher | Pages | PDF | TeX Source | Added | Files |")
                sections.append("| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |")
                for b in cat_books:
                    pdf_raw = f"https://github.com/{repo}/raw/{branch}/{quote_rel_path(b['pdf_path'])}"
                    src_raw = f"https://github.com/{repo}/raw/{branch}/{quote_rel_path(b['source_path'])}"
                    ed = f" ({b['edition_en']})" if b.get("edition_en") else ""
                    title_col = f"**{b['title_en']}**{ed}<br/><sub>{b['title']}</sub>"
                    pub_col = f"{b['publisher_en']} ({b['publish_year']})"
                    links = f"[Download PDF]({pdf_raw}) · [TeX ZIP]({src_raw})"
                    sections.append(
                        f"| {title_col} | {b['author_en']} | {pub_col} | {b['pages']} | "
                        f"{b['typeset_size_mb']:.2f} MB | {b['source_size_mb']:.2f} MB | `{b['added_at']}` | {links} |"
                    )
                sections.append("")

    return "\n".join(sections).rstrip()


def render_tag_message(data: dict, target_date: str) -> str:
    cat_map = {c["id"]: c for c in data["categories"]}
    added = [b for b in data["books"] if b["added_at"] == target_date]
    updated = [b for b in data["books"] if b["updated_at"] == target_date and b["added_at"] != target_date]
    lines = [
        f"{target_date} 收录更新（新增 {len(added)} 本" + (f"，修订 {len(updated)} 本" if updated else "") + f"） / Update {target_date}",
        "",
    ]
    if added:
        lines.append("新增书目 / Added:")
        for b in added:
            c = cat_map[b["category"]]["name_zh"]
            ed = f"（{b['edition']}）" if b.get("edition") and f"（{b['edition']}）" not in b["title"] else ""
            lines.append(
                f"- [{c}] 《{b['title']}》{ed} — {b['author']}（{b['pages']} 页 · PDF {b['typeset_size_mb']:.2f} MB · 源码 {b['source_size_mb']:.2f} MB）"
            )
        lines.append("")
    if updated:
        lines.append("修订更新 / Updated:")
        for b in updated:
            c = cat_map[b["category"]]["name_zh"]
            ed = f"（{b['edition']}）" if b.get("edition") and f"（{b['edition']}）" not in b["title"] else ""
            lines.append(f"- [{c}] 《{b['title']}》{ed} — {b['author']}")
        lines.append("")
    extra_notes = data.get("changelog_notes", {}).get(target_date, [])
    if extra_notes:
        lines.append("优化与调整 / Changed:")
        for note in extra_notes:
            lines.append(f"- {note}")
        lines.append("")
    lines.append(f"完整记录见 CHANGELOG.md / Full log in CHANGELOG.md")
    return "\n".join(lines).rstrip() + "\n"


def replace_block(content: str, marker: str, body: str) -> str:
    start_tag = f"<!-- {marker}:START -->"
    end_tag = f"<!-- {marker}:END -->"
    start_idx = content.find(start_tag)
    end_idx = content.find(end_tag)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise ValueError(f"Missing marker pair {start_tag} ... {end_tag}")
    before = content[: start_idx + len(start_tag)]
    after = content[end_idx:]
    return f"{before}\n{body}\n{after}"


def build_readme(path: Path, data: dict, lang: str) -> str:
    text = path.read_text(encoding="utf-8")
    text = replace_block(text, "STATS", render_stats(data, lang))
    text = replace_block(text, "RECENT", render_recent(data, lang))
    text = replace_block(text, "CATALOG", render_catalog(data, lang))
    return text


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Validate without modifying files")
    parser.add_argument("--tag-message", metavar="YYYY-MM-DD", help="Print standardized annotated tag message for a date")
    args = parser.parse_args()

    data = json.loads(BOOKS_JSON.read_text(encoding="utf-8"))

    if args.tag_message:
        sys.stdout.buffer.write(render_tag_message(data, args.tag_message).encode("utf-8"))
        return 0

    errors = validate_repo(data)
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    expected_zh = build_readme(README_ZH, data, "zh")
    expected_en = build_readme(README_EN, data, "en")
    raw_books_json = BOOKS_JSON.read_text(encoding="utf-8")

    if args.check:
        out_of_sync = []
        if README_ZH.read_text(encoding="utf-8") != expected_zh:
            out_of_sync.append("README.md")
        if README_EN.read_text(encoding="utf-8") != expected_en:
            out_of_sync.append("README.en.md")
        if not DOCS_BOOKS_JSON.is_file() or DOCS_BOOKS_JSON.read_text(encoding="utf-8") != raw_books_json:
            out_of_sync.append("docs/books.json")
        if out_of_sync:
            print(
                f"OUT OF SYNC: {', '.join(out_of_sync)}. Run `python scripts/sync_catalog.py`.",
                file=sys.stderr,
            )
            return 1
        print(f"CHECK PASSED: {len(data['books'])} books verified, READMEs & docs/books.json in sync.")
        return 0

    README_ZH.write_text(expected_zh, encoding="utf-8", newline="\n")
    README_EN.write_text(expected_en, encoding="utf-8", newline="\n")
    DOCS_BOOKS_JSON.parent.mkdir(parents=True, exist_ok=True)
    DOCS_BOOKS_JSON.write_text(raw_books_json, encoding="utf-8", newline="\n")
    print(f"SYNCED: {len(data['books'])} books -> README.md, README.en.md, docs/books.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
