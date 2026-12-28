# Evidence Standards, Scope & Provenance

**Edition cutoff:** `2026-12-28`  
**Indexed corpus:** **395 curated sources** (`S001–S309` baseline compiled through `2026-10-20` + `S310–S395` Q4 frontier additions verified through `2026-12-28`), including **135 must-read (★5)** entries and **176 releases from 2026**.

## 1. Evidence Tiers

Every number and claim in this Atlas falls into one of three explicit tiers:

1. **Primary Technical Sources (default):** Published arXiv papers, peer-reviewed articles (e.g., *Nature*, OSDI, ICLR, NeurIPS), official frontier-lab technical reports/system cards, official engineering blogs, and open-source repositories/releases inspected directly (including 7 codebases inspected locally: `AgentENV`, `NVIDIA-NeMo/Gym`, `PrimeIntellect-ai/verifiers`, `e2b-dev/E2B`, `AgentGym`, `AgentGym-RL`, `llm-as-a-verifier`).
2. **Cross-Stack Benchmarks & Practitioner Interviews (explicitly labeled):** Structured comparisons and interviews such as Epoch AI's 18-practitioner survey on RL environment pricing, AI Evals' November 2026 gym comparison, and Benchmark Almanac / BenchLM Terminal-Bench 2.1 aggregations.
3. **Secondary Industry Reporting (explicitly prefixed "reported" / "据报道"):** Funding figures, private investment talks, or unreleased internal budgets reported by *The Information*, *TechCrunch*, or *Business Insider*.

## 2. Corpus Breakdown (395 Sources)

- **By Category:** RL Training Frameworks (72), Frontier Lab Reports & Blogs (42), Sandbox & Execution Infra (39), Verifier & Reward Design (36), Code & SWE Environments (35), Reward Hacking & Security (32), Environment Synthesis & Scaling (26), Web/Search/DeepResearch (24), Gym Libraries & Env Hubs (20), GUI/Computer-Use (16), Games & Reasoning Puzzles (15), Tool-Use & MCP (14), Terminal/CLI (10), Industry Analysis (10), Surveys (4).
- **By Year:** Pre-2024 (11), 2024 (27), 2025 (181), 2026 (176 — including 89 in Q4 through Dec 28).
- **Frontier Lab Coverage:** 12 named labs (`Qwen/Alibaba`, `Meta Muse/MSL`, `Google Gemini/DeepMind`, `OpenAI`, `ByteDance Seed`, `Anthropic`, `MiniMax`, `GLM/Zhipu`, `Kimi/Moonshot`, `xAI Grok`, `DeepSeek`, `Xiaomi MiMo`) plus open-source research coalitions (`NVIDIA`, `Microsoft Research`, `Prime Intellect`, `UC Berkeley SkyLab`, `Thinking Machines Lab`, `Amazon`, `Ant Group`, `Tencent Cloud`, `Baidu Frontier Research`, `Stanford`, `UNC Chapel Hill`, `JPMorgan AI Research`, `Fidian Team`, `Xiaohongshu RAI Studio`).

## 3. Known Caveats & Non-Claims

- **Closed-lab opacity:** OpenAI, Anthropic, Google, and xAI disclose selected safety, containment, and harness principles, but do not publish full internal sandbox cluster sizes or rollout engines. Missing cells in comparison tables indicate "not publicly disclosed", not "non-existent".
- **Benchmark version drift:** Scores across Terminal-Bench 2.0 / 2.1 / 4.0 or SWE-bench Verified vs. Pro Verified depend heavily on harness choice, resource limits (Anthropic showed relaxing hard container caps shifts TB2.0 success by +6 pp), and reasoning effort.
- **No synthetic inflation:** The 395 sources are deduplicated by canonical artifact (URL & arXiv ID). Curated views (e.g., 135 must-reads, 12 lab profiles, 6 family-tree pillars) are subsets of the corpus and must not be summed together.

## 4. Machine-Readable Artifacts & Single Source of Truth

- `data/atlas-meta.json`: Canonical edition metadata, cutoff date, version, and watched upstream repos.
- `data/sources.json` and `data/sources.csv`: Complete 395-record catalog.
- `data/tables.json`: Structured matrices for labs (14), frameworks (14), sandboxes (36), domain environments (51), verifier taxonomy (15), and reward-hacking cases (17), plus auto-computed `stats`.
- `survey/Agentic_RL_Gym_Sources.xlsx`: Full 12-sheet Excel workbook with synchronized structured tables and live Dashboard formulas.
- `scripts/add_source.py`, `scripts/export_data.py`, `scripts/generate_visuals.py`, `scripts/check.mjs`: Self-contained update, build, visual generation, and CI validation toolchain.
