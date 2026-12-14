#!/usr/bin/env python3
"""Add or update a canonical source entry in data/sources.json with validation
and deduplication, then optionally rebuild derived Atlas artifacts.

Usage:
  python3 scripts/add_source.py --json-file new_sources.json --rebuild
  cat entry.json | python3 scripts/add_source.py --stdin --rebuild
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

REPO_DIR = Path(__file__).resolve().parent.parent
SOURCES_PATH = REPO_DIR / "data" / "sources.json"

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

DATE_RE = re.compile(r"^\d{4}(?:-\d{2}(?:-\d{2})?)?$")
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", re.I)


def norm_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip().rstrip("/")
    u = re.sub(r"^https?://(www\.)?", "", u, flags=re.I)
    return u.lower()


def extract_arxiv_id(text: str) -> str:
    m = ARXIV_RE.search(text or "")
    return m.group(1) if m else ""


def derive_year_quarter(date_str: str) -> tuple[int, str]:
    m = re.match(r"^(\d{4})(?:-(\d{2}))?", date_str or "")
    if not m:
        return 0, ""
    year = int(m.group(1))
    if not m.group(2):
        return year, ""
    month = int(m.group(2))
    q = f"Q{(month - 1) // 3 + 1}"
    return year, q


def next_source_id(sources: list[dict]) -> str:
    nums = []
    for s in sources:
        m = re.match(r"^S(\d+)$", str(s.get("id", "")))
        if m:
            nums.append(int(m.group(1)))
    nxt = (max(nums) + 1) if nums else 1
    return f"S{nxt:03d}"


def validate_entry(raw: dict) -> dict:
    for req in ("title", "url", "date", "category", "summary"):
        if not str(raw.get(req, "")).strip():
            raise ValueError(f"Missing required field '{req}' in entry: {raw.get('title', '<untitled>')}")

    date_str = str(raw["date"]).strip()
    if not DATE_RE.match(date_str):
        raise ValueError(f"Invalid date format '{date_str}' (expected YYYY, YYYY-MM, or YYYY-MM-DD)")

    url = str(raw["url"]).strip()
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid URL: {url}")

    cat = str(raw["category"]).strip()
    if cat not in CAT_EN:
        raise ValueError(f"Unknown category '{cat}'. Valid: {', '.join(CAT_EN.keys())}")

    year, quarter = derive_year_quarter(date_str)
    imp = int(raw.get("importance", 4))
    if imp < 1 or imp > 5:
        raise ValueError(f"Importance must be 1..5, got {imp}")

    arxiv_url = str(raw.get("arxiv") or "").strip()
    if not arxiv_url and "arxiv.org/" in url:
        arxiv_url = url

    return {
        "id": str(raw.get("id") or "").strip(),
        "category": cat,
        "category_en": CAT_EN[cat],
        "date": date_str,
        "year": int(raw.get("year") or year),
        "quarter": str(raw.get("quarter") or quarter).strip(),
        "lab": str(raw.get("lab") or "Other").strip(),
        "org": str(raw.get("org") or "").strip(),
        "type": str(raw.get("type") or "Paper").strip(),
        "title": str(raw["title"]).strip(),
        "summary": str(raw["summary"]).strip(),
        "summary_en": str(raw.get("summary_en") or "").strip(),
        "highlight": str(raw.get("highlight") or "").strip(),
        "components": str(raw.get("components") or "").strip(),
        "domains": str(raw.get("domains") or "").strip(),
        "metrics": str(raw.get("metrics") or "").strip(),
        "stars": str(raw.get("stars") or "").strip(),
        "importance": imp,
        "url": url,
        "github": str(raw.get("github") or "").strip(),
        "arxiv": arxiv_url,
        "frontier_add": bool(raw.get("frontier_add", True)),
        "edition_added": str(raw.get("edition_added") or "").strip(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Add validated sources to data/sources.json")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--json-file", type=Path, help="Path to JSON object or array of source objects")
    group.add_argument("--stdin", action="store_true", help="Read JSON object or array from stdin")
    parser.add_argument("--update-existing", action="store_true", help="Update matching URL/arXiv/ID instead of skipping")
    parser.add_argument("--rebuild", action="store_true", help="Run export_data.py and generate_visuals.py after adding")
    args = parser.parse_args()

    payload = json.load(sys.stdin) if args.stdin else json.loads(args.json_file.read_text(encoding="utf-8"))
    incoming = payload if isinstance(payload, list) else [payload]

    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    by_url = {norm_url(s.get("url", "")): idx for idx, s in enumerate(sources) if s.get("url")}
    by_arxiv = {
        aid: idx
        for idx, s in enumerate(sources)
        if (aid := extract_arxiv_id(s.get("arxiv", "") or s.get("url", "")))
    }
    by_id = {s["id"]: idx for idx, s in enumerate(sources) if s.get("id")}

    added, updated, skipped = 0, 0, 0
    for raw in incoming:
        entry = validate_entry(raw)
        nurl = norm_url(entry["url"])
        aid = extract_arxiv_id(entry["arxiv"] or entry["url"])

        match_idx = None
        if entry["id"] and entry["id"] in by_id:
            match_idx = by_id[entry["id"]]
        elif nurl in by_url:
            match_idx = by_url[nurl]
        elif aid and aid in by_arxiv:
            match_idx = by_arxiv[aid]

        if match_idx is not None:
            if args.update_existing:
                entry["id"] = sources[match_idx]["id"]
                sources[match_idx] = entry
                updated += 1
                print(f"Updated {entry['id']}: {entry['title']}")
            else:
                skipped += 1
                print(f"Skipped duplicate ({sources[match_idx]['id']}): {entry['title']}")
            continue

        if not entry["id"]:
            entry["id"] = next_source_id(sources)
        idx = len(sources)
        sources.append(entry)
        by_id[entry["id"]] = idx
        by_url[nurl] = idx
        if aid:
            by_arxiv[aid] = idx
        added += 1
        print(f"Added {entry['id']}: {entry['title']}")

    sources.sort(key=lambda x: (x.get("date", ""), x.get("id", "")), reverse=True)
    SOURCES_PATH.write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Done: added={added}, updated={updated}, skipped={skipped}, total={len(sources)}")

    if args.rebuild:
        subprocess.run([sys.executable, str(REPO_DIR / "scripts" / "export_data.py")], check=True)
        subprocess.run([sys.executable, str(REPO_DIR / "scripts" / "generate_visuals.py")], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
