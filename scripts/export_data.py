#!/usr/bin/env python3
"""Self-contained, idempotent Atlas data builder.

Single Source of Truth (all inside this repository):
  - data/atlas-meta.json                       (edition metadata & cutoff date)
  - data/sources.json                          (canonical curated source catalog)
  - data/tables.json                           (canonical comparison matrices)
  - survey/Agentic_RL_Gym_Implementation_Guide.md (canonical Chinese engineering guide)

Rebuilds / synchronizes:
  - data/sources.json                          (normalized & sorted newest-first)
  - data/sources.csv                           (UTF-8 BOM CSV export)
  - data/tables.json                           (recomputed stats block)
  - data/guide-sections.json                   (chapter-split JSON for Web Atlas)
  - survey/Agentic_RL_Gym_Sources.xlsx         (12-sheet Excel workbook + dynamic table ranges)
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

REPO_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_DIR / "data"
SURVEY_DIR = REPO_DIR / "survey"

META_PATH = DATA_DIR / "atlas-meta.json"
SOURCES_PATH = DATA_DIR / "sources.json"
CSV_PATH = DATA_DIR / "sources.csv"
TABLES_PATH = DATA_DIR / "tables.json"
GUIDE_JSON_PATH = DATA_DIR / "guide-sections.json"
XLSX_PATH = SURVEY_DIR / "Agentic_RL_Gym_Sources.xlsx"
GUIDE_MD_PATH = SURVEY_DIR / "Agentic_RL_Gym_Implementation_Guide.md"

CAT_EN = {
    "RL训练框架": "RL Training Frameworks",
    "前沿基模技术报告/博客": "Frontier Lab Reports & Blogs",
    "代码/SWE环境": "Code & SWE Environments",
    "Verifier/Reward设计": "Verifier & Reward Design",
    "沙箱与执行基础设施": "Sandbox & Execution Infra",
    "Reward Hacking与安全": "Reward Hacking & Security",
    "环境合成与扩展": "Environment Synthesis & Scaling",
    "Web/搜索/DeepResearch环境": "Web, Search & DeepResearch",
    "游戏/推理谜题环境": "Games & Reasoning Puzzles",
    "工具调用/MCP环境": "Tool-Use & MCP Environments",
    "环境库/Gym/环境Hub": "Gym Libraries & Env Hubs",
    "GUI/Computer-Use环境": "GUI & Computer-Use Envs",
    "终端/CLI环境": "Terminal & CLI Environments",
    "行业分析博客": "Industry & Market Analysis",
    "综述": "Surveys & Overviews",
}

CH_EN_MAP = {
    "0": "TL;DR: Ten Core Findings",
    "1": "Conceptual Framework: What Is an Agentic RL Gym?",
    "2": "Environment Interface Layer: Env API, Harness & TITO",
    "3": "Rollout Engine: Sync, Async & Long-Tail Control",
    "4": "Sandbox & Execution Infrastructure",
    "5": "Verifier & Reward Design",
    "6": "Environment Synthesis & Scaling",
    "7": "Domain Environments: SWE, CLI, Web, GUI, MCP & Games",
    "8": "Frontier Lab Blueprints (12 Labs Compared)",
    "9": "Reward Hacking & Training Governance",
    "10": "Industry Landscape: Why Environments Are the Bottleneck",
    "11": "Engineering Blueprint: Building an Agentic RL Gym",
    "12": "2026 Q4 Frontier Addendum (Oct–Dec 2026)",
}


def clean(val) -> str:
    if val is None:
        return ""
    return str(val).strip()


def derive_year_quarter(date_str: str) -> tuple[int, str]:
    m = re.match(r"^(\d{4})(?:-(\d{2}))?", date_str or "")
    if not m:
        return 0, ""
    y = int(m.group(1))
    if not m.group(2):
        return y, ""
    month = int(m.group(2))
    return y, f"Q{(month - 1) // 3 + 1}"


def hyperlink_or_text(url: str):
    url = clean(url)
    if url.startswith(("http://", "https://")) and '"' not in url:
        return f'=HYPERLINK("{url}")'
    return url or None


def rewrite_sheet_rows(ws, rows: list[list], table_name: str | None = None, end_col_idx: int | None = None):
    """Replace data rows starting at row 4 cleanly and update structured Excel table range."""
    if ws.max_row >= 4:
        ws.delete_rows(4, ws.max_row - 3)
    for row in rows:
        ws.append(row)
    if table_name and table_name in ws.tables:
        last_row = max(4, 3 + len(rows))
        col_count = end_col_idx or ws.max_column
        col_letter = get_column_letter(col_count)
        ws.tables[table_name].ref = f"A3:{col_letter}{last_row}"


def rebuild_sources_and_tables() -> dict:
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    sources_raw = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    tables = json.loads(TABLES_PATH.read_text(encoding="utf-8"))

    # Normalize every source row consistently
    sources = []
    for s in sources_raw:
        date_str = clean(s.get("date"))
        y_auto, q_auto = derive_year_quarter(date_str)
        cat = clean(s.get("category"))
        item = {
            "id": clean(s.get("id")),
            "category": cat,
            "category_en": CAT_EN.get(cat, clean(s.get("category_en")) or cat),
            "date": date_str,
            "year": int(s.get("year") or y_auto),
            "quarter": clean(s.get("quarter")) or q_auto,
            "lab": clean(s.get("lab")) or "Other",
            "org": clean(s.get("org")),
            "type": clean(s.get("type")),
            "title": clean(s.get("title")),
            "summary": clean(s.get("summary")),
            "summary_en": clean(s.get("summary_en")),
            "highlight": clean(s.get("highlight")),
            "components": clean(s.get("components")),
            "domains": clean(s.get("domains")),
            "metrics": clean(s.get("metrics")),
            "stars": clean(s.get("stars")),
            "importance": int(s.get("importance") or 3),
            "url": clean(s.get("url")),
            "github": clean(s.get("github")),
            "arxiv": clean(s.get("arxiv")),
            "frontier_add": bool(s.get("frontier_add", False)),
        }
        if clean(s.get("edition_added")):
            item["edition_added"] = clean(s.get("edition_added"))
        sources.append(item)

    sources_sorted = sorted(sources, key=lambda x: (x["date"], x["id"]), reverse=True)
    SOURCES_PATH.write_text(json.dumps(sources_sorted, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Export CSV (UTF-8 BOM for clean Excel import)
    fieldnames = [
        "id", "date", "year", "quarter", "category_en", "category",
        "lab", "org", "type", "importance", "title", "summary", "summary_en",
        "highlight", "metrics", "components", "domains", "url", "github", "arxiv",
    ]
    with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for s in sources_sorted:
            writer.writerow({k: s.get(k, "") for k in fieldnames})

    # Recompute stats in tables.json
    frontier_count = sum(1 for s in sources_sorted if s["frontier_add"])
    stats = {
        "cutoff_date": meta["cutoff_date"],
        "version": meta["version"],
        "total": len(sources_sorted),
        "baseline": len(sources_sorted) - frontier_count,
        "frontier_q4_additions": frontier_count,
        "must_read": sum(1 for s in sources_sorted if s["importance"] == 5),
        "year_2026": sum(1 for s in sources_sorted if s["year"] == 2026),
        "by_year": dict(sorted(Counter(str(s["year"]) for s in sources_sorted if s["year"]).items())),
        "by_quarter_25_26": dict(sorted(
            Counter(
                f"{s['year']}-{s['quarter']}"
                for s in sources_sorted
                if s["year"] in (2024, 2025, 2026) and s["quarter"]
            ).items()
        )),
        "by_category": dict(Counter(s["category_en"] for s in sources_sorted).most_common()),
        "by_lab": dict(Counter(s["lab"] for s in sources_sorted if s["lab"] != "Other").most_common()),
        "table_counts": {
            "labs": len(tables.get("labs", [])),
            "frameworks": len(tables.get("frameworks", [])),
            "sandboxes": len(tables.get("sandboxes", [])),
            "domain_envs": len(tables.get("domain_envs", [])),
            "verifiers": len(tables.get("verifiers", [])),
            "hacking": len(tables.get("hacking", [])),
        },
    }
    tables["stats"] = stats
    TABLES_PATH.write_text(json.dumps(tables, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Sync Excel workbook idempotently in-place (preserving workbook layout, Dashboard formulas & styles)
    if XLSX_PATH.exists():
        wb = openpyxl.load_workbook(XLSX_PATH)
        cutoff = meta["cutoff_date"]

        # Dashboard date note
        if "统计汇总 Dashboard" in wb.sheetnames:
            ws_dash = wb["统计汇总 Dashboard"]
            ws_dash["B2"] = (
                f"数据源：「全部来源 All Sources」表（tblSources）· 检索截至 {cutoff} · "
                "所有统计均为实时公式（COUNTIFS / AVERAGEIFS），修改或追加来源后自动更新"
            )

        # All Sources (ordered by ID ascending so S001..SNNN stays clean and stable)
        sources_by_id = sorted(
            sources_sorted,
            key=lambda x: (int(m.group(1)) if (m := re.match(r"^S(\d+)$", x["id"])) else 999999, x["id"]),
        )
        ws_all = wb["全部来源 All Sources"]
        ws_all["A2"] = (
            f"共 {stats['total']} 条来源（基线 {stats['baseline']} 条 + 2026 Q4 前沿增补 {stats['frontier_q4_additions']} 条）· 检索截至 {cutoff}"
        )
        all_rows = []
        for s in sources_by_id:
            all_rows.append([
                s["id"], s["category"], s["date"], s["year"] or None, s["quarter"] or None,
                s["lab"], s["org"], s["type"], s["title"], s["summary"], s["highlight"],
                s["components"], s["domains"], s["metrics"], s["stars"] or None,
                s["importance"], hyperlink_or_text(s["url"]),
                hyperlink_or_text(s["github"]), hyperlink_or_text(s["arxiv"]),
            ])
        rewrite_sheet_rows(ws_all, all_rows, table_name="tblSources", end_col_idx=19)

        # Frontier Labs view (lab != Other, sorted by lab then date desc)
        ws_fl = wb["前沿团队视图 Frontier Labs"]
        fl_items = sorted(
            [s for s in sources_sorted if s["lab"] != "Other"],
            key=lambda x: (x["lab"], x["date"], x["id"]),
            reverse=False,
        )
        # Preserve descending date within each lab
        fl_items = sorted(
            [s for s in sources_sorted if s["lab"] != "Other"],
            key=lambda x: (x["lab"], -int(re.sub(r"\D", "", (x["date"] + "00000000")[:10]) or 0)),
        )
        fl_rows = [
            [
                s["id"], s["category"], s["date"], s["year"] or None, s["lab"], s["org"],
                s["type"], s["title"], s["summary"], s["highlight"], s["components"],
                s["domains"], s["metrics"], s["stars"] or None, s["importance"],
                hyperlink_or_text(s["url"]), hyperlink_or_text(s["github"]), hyperlink_or_text(s["arxiv"]),
            ]
            for s in fl_items
        ]
        rewrite_sheet_rows(ws_fl, fl_rows, table_name="tblFrontierLabs", end_col_idx=18)

        # Must-Read sheet (importance == 5)
        ws_mr = wb["必读清单 Must-Read"]
        mr_items = [s for s in sources_sorted if s["importance"] == 5]
        mr_rows = [
            [
                s["id"], s["category"], s["date"], s["lab"], s["type"],
                s["title"], s["highlight"], hyperlink_or_text(s["url"]),
            ]
            for s in mr_items
        ]
        rewrite_sheet_rows(ws_mr, mr_rows, table_name="tblMustRead", end_col_idx=8)

        # 2026 Updates sheet (year == 2026, newest first)
        ws_26 = wb["2026 新进展 2026 Updates"]
        s26_items = [s for s in sources_sorted if s["year"] == 2026]
        ws_26["A2"] = (
            f"共 {len(s26_items)} 条 2026 年来源（含 2026 Q4 增补 {stats['frontier_q4_additions']} 条）· 检索截至 {cutoff}"
        )
        s26_rows = [
            [
                s["id"], s["date"], s["category"], s["lab"], s["type"],
                s["title"], s["summary"], s["highlight"], hyperlink_or_text(s["url"]),
            ]
            for s in s26_items
        ]
        rewrite_sheet_rows(ws_26, s26_rows, table_name="tblUpdates_2026", end_col_idx=9)

        # Sync the 6 structured comparison sheets from tables.json
        sheet_map = [
            ("团队方案画像 Lab Profiles", "labs", set()),
            ("框架对比 Frameworks", "frameworks", {"链接"}),
            ("沙箱与规模 Sandbox & Scale", "sandboxes", {"来源"}),
            ("领域环境对比 Domain Envs", "domain_envs", set()),
            ("Verifier 分类 Taxonomy", "verifiers", set()),
            ("Reward Hacking 案例", "hacking", {"来源"}),
        ]
        for sname, key, link_cols in sheet_map:
            if sname not in wb.sheetnames or not tables.get(key):
                continue
            ws_t = wb[sname]
            headers = [clean(ws_t.cell(3, c).value) for c in range(1, ws_t.max_column + 1)]
            # Update Frameworks star column header if it carries an old date
            t_rows = []
            for row_dict in tables[key]:
                vals = []
                for h in headers:
                    val = row_dict.get(h, "")
                    if not val and h.startswith("GitHub Stars"):
                        for dk, dv in row_dict.items():
                            if dk.startswith("GitHub Stars"):
                                val = dv
                                break
                    vals.append(hyperlink_or_text(val) if h in link_cols else (val or None))
                t_rows.append(vals)
            rewrite_sheet_rows(ws_t, t_rows)

        wb.save(XLSX_PATH)

    print(
        f"Exported {stats['total']} sources ({stats['year_2026']} in 2026, {stats['must_read']} ★5), "
        f"labs={stats['table_counts']['labs']}, frameworks={stats['table_counts']['frameworks']}, "
        f"sandboxes={stats['table_counts']['sandboxes']}, domains={stats['table_counts']['domain_envs']}"
    )
    return stats


def export_guide() -> int:
    updated = GUIDE_MD_PATH.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(?=## )", updated)
    preamble = parts[0].strip()
    chapters = []
    for idx, block in enumerate(parts[1:]):
        first_line = block.splitlines()[0].lstrip("# ").strip()
        if first_line == "目录":
            continue
        m = re.match(r"^(\d+)\.?\s*(.*)$", first_line)
        if m:
            num, zh_title = m.group(1), m.group(2)
            cid = f"ch{num}"
            en_title = CH_EN_MAP.get(num, first_line)
        elif first_line.startswith("附录 A"):
            cid, num, zh_title, en_title = "appA", "A", first_line, "Appendix A: Equations Cheat Sheet"
        elif first_line.startswith("附录 B"):
            cid, num, zh_title, en_title = "appB", "B", first_line, "Appendix B: Glossary"
        elif first_line.startswith("附录 C"):
            cid, num, zh_title, en_title = "appC", "C", first_line, "Appendix C: Core Must-Read Sources"
        else:
            cid, num, zh_title, en_title = f"sec{idx}", str(idx), first_line, first_line
        body = "\n".join(block.splitlines()[1:]).strip()
        chapters.append(
            {
                "id": cid,
                "num": num,
                "title_zh": zh_title,
                "title_en": en_title,
                "markdown": body,
            }
        )

    GUIDE_JSON_PATH.write_text(
        json.dumps({"preamble": preamble, "chapters": chapters}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Exported {len(chapters)} guide chapters to {GUIDE_JSON_PATH.relative_to(REPO_DIR)}")
    return len(chapters)


if __name__ == "__main__":
    stats = rebuild_sources_and_tables()
    export_guide()
    print("Stats:", json.dumps(stats, indent=2, ensure_ascii=False))
