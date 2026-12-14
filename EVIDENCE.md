# Evidence Standards, Scope & Provenance

**Edition cutoff:** `2026-12-14`  
**Indexed corpus:** **342 curated sources** (`S001–S309` baseline compiled through `2026-10-20` + `S310–S342` Q4 frontier additions verified through `2026-12-14`), including **111 must-read (★5)** entries and **123 releases from 2026**.

## 1. Evidence Tiers

Every number and claim in this Atlas falls into one of three explicit tiers:

1. **Primary Technical Sources (default):** Published arXiv papers, peer-reviewed articles (e.g., *Nature*, OSDI, ICLR, NeurIPS), official frontier-lab technical reports/system cards, official engineering blogs, and open-source repositories/releases inspected directly (including 7 codebases inspected locally: `AgentENV`, `NVIDIA-NeMo/Gym`, `PrimeIntellect-ai/verifiers`, `e2b-dev/E2B`, `AgentGym`, `AgentGym-RL`, `llm-as-a-verifier`).
2. **Cross-Stack Benchmarks & Practitioner Interviews (explicitly labeled):** Structured comparisons and interviews such as Epoch AI's 18-practitioner survey on RL environment pricing, AI Evals' November 2026 gym comparison, and Benchmark Almanac / BenchLM Terminal-Bench 2.1 aggregations.
3. **Secondary Industry Reporting (explicitly prefixed "reported" / "据报道"):** Funding figures, private investment talks, or unreleased internal budgets reported by *The Information*, *TechCrunch*, or *Business Insider*.

## 2. Corpus Breakdown (342 Sources)

- **By Category:** RL Training Frameworks (61), Frontier Lab Reports & Blogs (40), Code & SWE Environments (31), Sandbox & Execution Infra (29), Verifier & Reward Design (29), Reward Hacking & Security (25), Environment Synthesis & Scaling (24), Web/Search/DeepResearch (22), Gym Libraries & Env Hubs (16), Games & Reasoning Puzzles (15), Tool-Use & MCP (14), GUI/Computer-Use (13), Industry Analysis (10), Terminal/CLI (9), Surveys (4).
- **By Year:** Pre-2024 (11), 2024 (27), 2025 (181), 2026 (123 — including 36 in Q4 through Dec 14).
- **Frontier Lab Coverage:** 12 named labs (`Qwen/Alibaba`, `OpenAI`, `Meta Muse/MSL`, `ByteDance Seed`, `Google Gemini/DeepMind`, `Anthropic`, `MiniMax`, `GLM/Zhipu`, `xAI Grok`, `Kimi/Moonshot`, `DeepSeek`, `Xiaomi MiMo`) plus open-source research coalitions (`NVIDIA`, `Microsoft Research`, `Prime Intellect`, `UC Berkeley SkyLab`, `Thinking Machines Lab`, `Amazon`, `Ant Group`, `Baidu Frontier Research`, `Stanford`, `UNC Chapel Hill`).

## 3. Known Caveats & Non-Claims

- **Closed-lab opacity:** OpenAI, Anthropic, Google, and xAI disclose selected safety, containment, and harness principles, but do not publish full internal sandbox cluster sizes or rollout engines. Missing cells in comparison tables indicate "not publicly disclosed", not "non-existent".
- **Benchmark version drift:** Scores across Terminal-Bench 2.0 / 2.1 / 4.0 or SWE-bench Verified vs. Pro Verified depend heavily on harness choice, resource limits (Anthropic showed relaxing hard container caps shifts TB2.0 success by +6 pp), and reasoning effort.
- **No synthetic inflation:** The 342 sources are deduplicated by canonical artifact (URL & arXiv ID). Curated views (e.g., 111 must-reads, 12 lab profiles, 6 family-tree pillars) are subsets of the corpus and must not be summed together.

## 4. Machine-Readable Artifacts & Single Source of Truth

- `data/atlas-meta.json`: Canonical edition metadata, cutoff date, version, and watched upstream repos.
- `data/sources.json` and `data/sources.csv`: Complete 342-record catalog.
- `data/tables.json`: Structured matrices for labs (14), frameworks (13), sandboxes (28), domain environments (41), verifier taxonomy (12), and reward-hacking cases (12), plus auto-computed `stats`.
- `survey/Agentic_RL_Gym_Sources.xlsx`: Full 12-sheet Excel workbook with synchronized structured tables and live Dashboard formulas.
- `scripts/add_source.py`, `scripts/export_data.py`, `scripts/generate_visuals.py`, `scripts/check.mjs`: Self-contained update, build, visual generation, and CI validation toolchain.
