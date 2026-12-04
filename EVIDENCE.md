# Evidence Standards, Scope & Provenance

**Edition cutoff:** `2026-12-04`  
**Indexed corpus:** **321 curated sources** (`S001–S309` baseline compiled through `2026-10-20` + `S310–S321` Q4 frontier additions verified through `2026-12-04`), including **96 must-read (★5)** entries and **102 releases from 2026**.

## 1. Evidence Tiers

Every number and claim in this Atlas falls into one of three explicit tiers:

1. **Primary Technical Sources (default):** Published arXiv papers, peer-reviewed articles (e.g., *Nature*, OSDI, ICLR), official frontier-lab technical reports/system cards, official engineering blogs, and open-source repositories inspected directly (including 7 codebases inspected locally: `AgentENV`, `NVIDIA-NeMo/Gym`, `PrimeIntellect-ai/verifiers`, `e2b-dev/E2B`, `AgentGym`, `AgentGym-RL`, `llm-as-a-verifier`).
2. **Cross-Stack Benchmarks & Practitioner Interviews (explicitly labeled):** Structured comparisons and interviews such as Epoch AI's 18-practitioner survey on RL environment pricing, AI Evals' November 2026 gym comparison, and Benchmark Almanac / BenchLM Terminal-Bench 2.1 aggregations.
3. **Secondary Industry Reporting (explicitly prefixed "reported" / "据报道"):** Funding figures, private investment talks, or unreleased internal budgets reported by *The Information*, *TechCrunch*, or *Business Insider*.

## 2. Corpus Breakdown (321 Sources)

- **By Category:** RL Training Frameworks (55), Frontier Lab Reports & Blogs (37), Code & SWE Environments (31), Verifier & Reward Design (29), Sandbox & Execution Infra (25), Reward Hacking & Security (22), Environment Synthesis & Scaling (22), Web/Search/DeepResearch (21), Games & Reasoning Puzzles (15), Gym Libraries & Env Hubs (14), Tool-Use & MCP (14), GUI/Computer-Use (13), Industry Analysis (10), Terminal/CLI (9), Surveys (4).
- **By Year:** Pre-2024 (11), 2024 (27), 2025 (181), 2026 (102 — including 15 in Q4 through Dec 4).
- **Frontier Lab Coverage:** 12 named labs (`Qwen/Alibaba`, `OpenAI`, `ByteDance Seed`, `Meta Muse/MSL`, `Google Gemini/DeepMind`, `Anthropic`, `MiniMax`, `xAI Grok`, `Kimi/Moonshot`, `GLM/Zhipu`, `DeepSeek`, `Xiaomi MiMo`) plus open-source research coalitions (`NVIDIA`, `Microsoft Research`, `Prime Intellect`, `UC Berkeley SkyLab`, `Thinking Machines Lab`, `Amazon`, `Ant Group`, `Meituan`).

## 3. Known Caveats & Non-Claims

- **Closed-lab opacity:** OpenAI, Anthropic, Google, and xAI disclose selected safety, containment, and harness principles, but do not publish full internal sandbox cluster sizes or rollout engines. Missing cells in comparison tables indicate "not publicly disclosed", not "non-existent".
- **Benchmark version drift:** Scores across Terminal-Bench 2.0 vs. 2.1 or SWE-bench Verified vs. Pro Verified depend heavily on harness choice, resource limits (Anthropic showed relaxing hard container caps shifts TB2.0 success by +6 pp), and reasoning effort.
- **No synthetic inflation:** The 321 sources are deduplicated by canonical artifact. Curated views (e.g., 96 must-reads, 12 lab profiles, 6 family-tree pillars) are subsets of the corpus and must not be summed together.

## 4. Machine-Readable Artifacts

- `data/sources.json` and `data/sources.csv`: Complete 321-record catalog.
- `data/tables.json`: Structured matrices for labs, frameworks, sandboxes, domain environments, verifier taxonomy, and reward-hacking cases.
- `survey/Agentic_RL_Gym_Sources.xlsx`: Full 12-sheet Excel workbook.
- `scripts/check.mjs`: Automated validation of schemas, links, and assets.
