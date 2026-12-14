# Changelog

All notable corpus updates, architectural refactors, and tooling additions to **Agentic RL Gym Atlas** are documented here.

## [2026.12.14] — 2026-12-14

### Frontier Corpus Additions (`S322–S342`, 321 → 342 Sources)
- **Google DeepMind Gemini 4 Post-Training (`S341–S342`):** Added VP Melvin Johnson & Omar Sanseviero's first-party post-training interview (100K-engineer Antigravity harness sync, mergeability & time-budgeted graders, RL exploration self-calibration, multimodal Gemini Decisions scorer, hardened Borg/K8s sandboxes) and **Gemini 4 Carbon** (strongest flagship, Antigravity `/swarm` parallel isolated workspaces + adversarial verifiers, alongside mid-tier Neon).
- **Sandbox Infrastructure:** Added **OpenSandbox v1.3.1** (4 GiB pause flush `19.8s → 1.0ms`, `overlaybd-ublkd` live guest recovery), **Yucca** (CXL 2.0 cross-node fork in `40–90ms`, `4.69×` geo-mean speedup), **SandWeaver** (decoupled interactive/verification scheduling, `+34%` throughput/$ vs AgentENV), and **Uvac** (predictive memory-curve packing, `+43%` throughput, 0 OOM kills).
- **Open Gym Standards:** Added **OpenEnv v1.0.0** (strict SemVer + `openenv harbor build-images` / `cr.hf.co`), **PrimeIntellect verifiers v0.5.0–v0.5.1** (joint VM+box memory-snapshot checkpointing & live steering).
- **Training Engines & Rollout:** Added **MiniMax-M4** (`MSynth` + scale-out/scale-in `MOPD` + `Forge`), **Tree-MSA** (`25%–83%` training token reduction, `1.4×–2.5×` speedup at 1M ctx), **verl v0.10.0** (unified QAT/NVFP4 quantized refit `k3_kl 0.060 → 0.0033` + Score Centering), **Miles v0.2.0** (TorchTitan + top-p mask replay + Score Centering), **CARAT**, **PaRe**, and **VeilGRPO**.
- **Domain Environments & Harness Evolution:** Added **OfficeRL** (675 OOXML rules across Word/Excel/PPT), **Feynman-0 Flash** (programmatic-test physics RL transferring to coding), and **SearchEvo** (3 locked eval layers + 4 evolvable execution layers).
- **Safety & Reward-Hacking Defenses:** Added **TMin** (academic-compute terminal reward-hacking model organism), **Imperfect Verifier Latent Susceptibility** (`arXiv:2612.10167`), and **SnapClaw** (stepwise least-privilege permission-flow control).

### Repository Refactor & Engineering Excellence
- **100% Self-Contained SSOT Pipeline:** Removed all machine-specific local paths from `scripts/export_data.py` and `scripts/generate_visuals.py`; introduced `data/atlas-meta.json` and `scripts/add_source.py`; fixed Excel structured table range expansion (`tblSources`, `tblFrontierLabs`, `tblMustRead`, `tblUpdates_2026`) so Dashboard formulas always reflect the full corpus.
- **Dynamic Web Atlas UX:** Eliminated hardcoded counts/dates in `assets/app.mjs`; fixed IME-safe search updates; added SVG lightbox zoom, keyboard `/` search shortcut, Library sorting & reset, enhanced Markdown rendering, and Open Graph metadata in `index.html`.
- **GitHub Community & CI Automation:** Added GitHub Pages deployment workflow (`.github/workflows/pages.yml`), Python syntax validation in `validate.yml`, structured Issue/PR templates, full EN/ZH README parity, and upgraded `scripts/check.mjs` with SSOT drift, portability, skill frontmatter, and optional `--check-urls` checks.
- **Autonomous Maintenance Skill:** Added [`.github/skills/atlas-maintain/SKILL.md`](.github/skills/atlas-maintain/SKILL.md) and schema reference for AI-driven daily updates and refactors, documented directly in `README.md` and `README.zh-CN.md`.

## [2026.12.04] — 2026-12-04

### Initial Release
- Launched bilingual Agentic RL Gym Atlas with 321 curated primary sources (`S001–S309` baseline + `S310–S321` Q4 additions), 6 comparison matrices, 7 native SVG plates + animated rollout GIF, 12-sheet Excel workbook, complete Chinese Implementation Guide, and offline-first interactive Web Atlas.
