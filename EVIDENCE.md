# Evidence Standards, Scope & Provenance

**Edition cutoff:** `2026-12-23`  
**Indexed corpus:** **366 curated sources** (`S001–S309` baseline compiled through `2026-10-20` + `S310–S366` Q4 frontier additions verified through `2026-12-23`), including **121 must-read (★5)** entries and **147 releases from 2026**.

## 1. Evidence Tiers

Every number and claim in this Atlas falls into one of three explicit tiers:

1. **Primary Technical Sources (default):** Published arXiv papers, peer-reviewed articles (e.g., *Nature*, OSDI, ICLR, NeurIPS), official frontier-lab technical reports/system cards, official engineering blogs, and open-source repositories/releases inspected directly (including 7 codebases inspected locally: `AgentENV`, `NVIDIA-NeMo/Gym`, `PrimeIntellect-ai/verifiers`, `e2b-dev/E2B`, `AgentGym`, `AgentGym-RL`, `llm-as-a-verifier`).
2. **Cross-Stack Benchmarks & Practitioner Interviews (explicitly labeled):** Structured comparisons and interviews such as Epoch AI's 18-practitioner survey on RL environment pricing, AI Evals' November 2026 gym comparison, and Benchmark Almanac / BenchLM Terminal-Bench 2.1 aggregations.
3. **Secondary Industry Reporting (explicitly prefixed "reported" / "据报道"):** Funding figures, private investment talks, or unreleased internal budgets reported by *The Information*, *TechCrunch*, or *Business Insider*.

## 2. Corpus Breakdown (366 Sources)

- **By Category:** RL Training Frameworks (66), Frontier Lab Reports & Blogs (41), Sandbox & Execution Infra (33), Code & SWE Environments (32), Verifier & Reward Design (31), Reward Hacking & Security (28), Environment Synthesis & Scaling (25), Web/Search/DeepResearch (23), Gym Libraries & Env Hubs (19), GUI/Computer-Use (15), Games & Reasoning Puzzles (15), Tool-Use & MCP (14), Terminal/CLI (10), Industry Analysis (10), Surveys (4).
- **By Year:** Pre-2024 (11), 2024 (27), 2025 (181), 2026 (147 — including 60 in Q4 through Dec 23).
- **Frontier Lab Coverage:** 12 named labs (`Qwen/Alibaba`, `Google Gemini/DeepMind`, `Meta Muse/MSL`, `OpenAI`, `ByteDance Seed`, `Anthropic`, `MiniMax`, `GLM/Zhipu`, `xAI Grok`, `Kimi/Moonshot`, `DeepSeek`, `Xiaomi MiMo`) plus open-source research coalitions (`NVIDIA`, `Microsoft Research`, `Prime Intellect`, `UC Berkeley SkyLab`, `Thinking Machines Lab`, `Amazon`, `Ant Group`, `Baidu Frontier Research`, `Stanford`, `UNC Chapel Hill`, `Xiaohongshu RAI Studio`).

## 3. Known Caveats & Non-Claims

- **Closed-lab opacity:** OpenAI, Anthropic, Google, and xAI disclose selected safety, containment, and harness principles, but do not publish full internal sandbox cluster sizes or rollout engines. Missing cells in comparison tables indicate "not publicly disclosed", not "non-existent".
- **Benchmark version drift:** Scores across Terminal-Bench 2.0 / 2.1 / 4.0 or SWE-bench Verified vs. Pro Verified depend heavily on harness choice, resource limits (Anthropic showed relaxing hard container caps shifts TB2.0 success by +6 pp), and reasoning effort.
- **No synthetic inflation:** The 366 sources are deduplicated by canonical artifact (URL & arXiv ID). Curated views (e.g., 121 must-reads, 12 lab profiles, 6 family-tree pillars) are subsets of the corpus and must not be summed together.

## 4. Machine-Readable Artifacts & Single Source of Truth

- `data/atlas-meta.json`: Canonical edition metadata, cutoff date, version, and watched upstream repos.
- `data/sources.json` and `data/sources.csv`: Complete 366-record catalog.
- `data/tables.json`: Structured matrices for labs (14), frameworks (14), sandboxes (32), domain environments (47), verifier taxonomy (13), and reward-hacking cases (14), plus auto-computed `stats`.
- `survey/Agentic_RL_Gym_Sources.xlsx`: Full 12-sheet Excel workbook with synchronized structured tables and live Dashboard formulas.
- `scripts/add_source.py`, `scripts/export_data.py`, `scripts/generate_visuals.py`, `scripts/check.mjs`: Self-contained update, build, visual generation, and CI validation toolchain.
