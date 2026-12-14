---
name: atlas-maintain
description: Autonomous daily/periodic update and architectural refactor workflow for Agentic RL Gym Atlas. Searches latest arXiv papers, GitHub releases, and frontier lab blogs after the current cutoff date, updates the SSOT corpus/tables/docs/visuals, conducts a repo-wide refactor audit, and runs full integrity checks.
---

# Atlas Maintain — Autonomous Update & Refactor Skill

## Overview
End-to-end maintenance SOP for **Agentic RL Gym Atlas** (`agentic-rl-gym-atlas`). Designed so an AI coding agent can autonomously:
1. Discover and verify new primary sources (arXiv papers, GitHub releases, frontier lab technical reports/blogs) published since `data/atlas-meta.json`'s `cutoff_date`.
2. Update the Single Source of Truth (SSOT) cleanly and rebuild all derived JSON/CSV/Excel/SVG/GIF artifacts.
3. Audit the repository holistically and apply surgical refactors to keep code, Web Atlas UX, bilingual docs, and GitHub hygiene at frontier quality.
4. Verify everything via automated checks before handing back a concise summary.

## When to Use
- User asks for a daily/weekly/periodic repo update ("日常更新", "自动更新 repo", "search latest Agentic RL Gym papers and update", "/atlas-maintain").
- User wants a combined literature refresh + repository refactor pass.
- Maintainer runs a scheduled refresh before cutting a new Atlas edition.

## Non-Negotiable Standards
- **Primary sources only by default:** arXiv papers, peer-reviewed papers, official lab technical reports/blogs, or public GitHub releases/codebases. Explicitly prefix secondary press reports with `reported` / `据报道`.
- **Concrete engineering signal required:** Include measurable metrics (sandbox concurrency, boot/fork/pause latency, KL parity, speedup, scaling exponents, verifier rule counts, reward-hacking rates) or structural protocol milestones. Skip pure benchmark hype with no gym/environment/verifier/sandbox engineering details.
- **Zero hallucination:** Every title, date, metric, arXiv ID, and URL must come directly from verified API/web output read during this session.
- **Zero local path leakage:** Never hardcode `/Users/...`, `/home/...`, or `C:\Users\...` anywhere in scripts, docs, or assets.
- **1 source = 1 canonical artifact:** Never bundle two unrelated papers into one source entry.

---

## Workflow

### Step 1 · Inspect Current Baseline
Read these files first to know the exact cutoff date, counts, and watched repositories:
- `data/atlas-meta.json` (`cutoff_date`, `version`, `watched_repos`)
- `data/tables.json` (`stats`)
- Run `git status` and `node scripts/check.mjs` to establish a clean baseline.

### Step 2 · Multi-Channel Frontier Retrieval (After `cutoff_date`)
Run all three discovery channels targeting `(cutoff_date - 3 days)` through `today` (3-day overlap catches late arXiv indexing while deduplication prevents duplicates):

1. **arXiv API Query (authoritative, zero-hallucination metadata):**
   Query `https://export.arxiv.org/api/query` with `submittedDate:[YYYYMMDD0000 TO YYYYMMDD2359]` across:
   - `("agentic reinforcement learning" OR "agentic RL")`
   - `("RL environment" OR "RL gym" OR "sandbox" OR "verifiable reward" OR "reward hacking") AND ("agent" OR "LLM")`
   - `("rollout" OR "off-policy" OR "GRPO") AND ("sandbox" OR "environment" OR "verifier" OR "harness")`
   Fetch full abstracts by `id_list=...` for shortlisted candidates before writing any summary or metric.

2. **GitHub Releases & Star Sweep (`watched_repos` in `data/atlas-meta.json`):**
   ```bash
   python3 -c "import json; print('\n'.join(json.load(open('data/atlas-meta.json'))['watched_repos']))" | while read -r repo; do
     echo "=== $repo ==="
     gh api "repos/$repo" --jq '{stars: .stargazers_count, pushed_at: .pushed_at}' 2>/dev/null || true
     gh api "repos/$repo/releases/latest" --jq '{tag: .tag_name, published: .published_at, name: .name}' 2>/dev/null || true
   done
   ```
   For any repo with a new minor/major release since `cutoff_date`, fetch full release notes via `gh api repos/<owner>/<repo>/releases/tags/<tag>`.

3. **Web Search for Frontier Labs & Industry Analyses:**
   Search recent disclosures from the 12 tracked frontier labs (`DeepSeek`, `Qwen/Alibaba`, `MiniMax`, `Xiaomi MiMo`, `Kimi/Moonshot`, `GLM/Zhipu`, `ByteDance Seed`, `OpenAI`, `Anthropic`, `Google DeepMind`, `xAI Grok`, `Meta MSL`) and open coalitions (`NVIDIA`, `Prime Intellect`, `Microsoft Research`, `Amazon`, `Stanford`, `UC Berkeley`).

### Step 3 · Curate, Deduplicate & Add to Canonical Corpus
1. Review candidate entries against [references/source-schema.md](references/source-schema.md).
2. Add verified entries using the built-in CLI (handles schema validation, URL/arXiv deduplication, and sequential `S###` ID assignment automatically):
   ```bash
   python3 scripts/add_source.py --json-file /tmp/new_sources.json
   ```
   (Delete any `/tmp` scratch file after running.)
3. Update `data/atlas-meta.json`: bump `cutoff_date` (`YYYY-MM-DD`) and `version` (`YYYY.MM.DD`). Add any major newly emerged open-source gym repo to `watched_repos`.
4. Update `data/tables.json` where relevant:
   - `sandboxes`: add new production sandbox platforms/schedulers
   - `frameworks`: refresh approximate GitHub star counts and major release capabilities
   - `labs`: append new frontier model/gym disclosures
   - `domain_envs`, `verifiers`, `hacking`: add new structural benchmarks, verifier paradigms, or documented reward-hacking mechanisms

### Step 4 · Update Narrative Docs, Guide & Visual Plates
Keep all bilingual narratives and visual plates aligned with the updated SSOT:
1. **`survey/Agentic_RL_Gym_Implementation_Guide.md`**: Update header cutoff date & source count; add concise subsections to the current quarterly addendum (§12 or start §13 when entering a new quarter/year).
2. **`docs/frontier-trends.en.md` & `docs/frontier-trends.zh-CN.md`**: Integrate structural shifts (keep forecasts falsifiable and evidence-grounded).
3. **`docs/glossary.en.md` & `docs/glossary.zh-CN.md`**: Add newly standardized terms (e.g., `Score Centering`, `Tree-MSA`, `Verifier Susceptibility`).
4. **`README.md` & `README.zh-CN.md`**: Update source counts, cutoff date, badges, Frontier Notebook table (keep top ~10–12 highest-impact recent breakthroughs), and Lab/Codebase summary rows if changed. Maintain full EN/ZH structural parity.
5. **`EVIDENCE.md`, `CITATION.cff`, `CHANGELOG.md`**: Update counts, category/year breakdown (from `export_data.py` output), `date-released`, `version`, and changelog entry.
6. **`scripts/generate_visuals.py` & `assets/app.mjs`**: If a landmark release reshapes a pillar, lab swimlane, or era card, update the corresponding label in `generate_visuals.py` and `PILLARS_INFO`/`ERAS_INFO` in `assets/app.mjs`.

### Step 5 · Rebuild All Derived Artifacts
Run the idempotent self-contained pipeline:
```bash
python3 scripts/export_data.py
python3 scripts/generate_visuals.py
```
This synchronizes `data/sources.json`, `data/sources.csv`, `data/tables.json` (`stats`), `data/guide-sections.json`, all 12 sheets + structured table ranges in `survey/Agentic_RL_Gym_Sources.xlsx`, all 7 SVGs, and `assets/rollout-pulse.gif`.

### Step 6 · Global Repository Health & Refactor Audit
Perform a focused engineering audit across six dimensions and apply surgical refactors whenever genuine issues are found:
1. **Portability & Self-Containment:** Confirm zero hardcoded machine paths or external dependencies outside the repo; verify scripts work from any checkout directory on macOS and Linux.
2. **SSOT & Drift Elimination:** Confirm counts, dates, and table sizes are dynamically derived in `assets/app.mjs` and `scripts/generate_visuals.py` rather than duplicated by hand.
3. **Web Atlas UX & Accessibility:** Check `index.html`, `assets/app.mjs`, and `assets/style.css` for broken controls, IME/focus bugs, mobile overflow, keyboard navigation, reduced-motion respect, and zero external CDN calls.
4. **Bilingual Parity:** Ensure `README.md` ↔ `README.zh-CN.md` and `docs/*.en.md` ↔ `docs/*.zh-CN.md` stay symmetric in depth and metrics.
5. **Visual Plate Quality:** Inspect any modified SVG/GIF for clipped text, overlapping pills, or outdated captions.
6. **GitHub Community & CI Hygiene:** Confirm `.github/workflows/validate.yml`, `.github/workflows/pages.yml`, Issue/PR templates, `CONTRIBUTING.md`, and `CHANGELOG.md` remain accurate and friction-free.

### Step 7 · Full Verification Gate, Commit & Git Push
Run all validation checks before committing:
```bash
python3 -m py_compile scripts/*.py
node scripts/check.mjs
node scripts/check.mjs --check-urls --frontier-only
```
Also verify the Web Atlas loads cleanly over local HTTP (`python3 -m http.server`) with zero 404s or JS errors (and check visually if browser tools are available).

Once **all verification checks pass**, always stage, commit, and push to the remote repository (`origin main` or current tracked branch):
```bash
git status -s
git add -A
git commit -m "chore(atlas): update corpus to YYYY-MM-DD (<N> sources) & refactor"
git push origin HEAD
```
Verify `git status` is clean and the remote branch matches `HEAD`.

Report to the user:
- Exact number of new sources added (with IDs, dates, titles, and why each matters)
- Updated corpus totals & cutoff date
- Summary of refactors applied
- Verification command results
- Commit hash and `git push` confirmation
