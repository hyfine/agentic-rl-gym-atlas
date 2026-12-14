# Contributing to Agentic RL Gym Atlas

Contributions are welcome — especially new verified environments, sandbox infrastructure papers, rollout engine benchmarks, verifier designs, and documented reward-hacking postmortems.

## What Makes a Strong Addition

1. **Primary source required:** Link to an arXiv preprint, official blog, system card, or public GitHub repository. Clearly flag any secondary reporting.
2. **Concrete engineering facts:** Include measurable metrics (concurrency, boot/fork latency, task count, pass@k / pass^k, or reward-hacking incidence) rather than marketing claims.
3. **Bilingual clarity:** Keep titles exact in their original language; provide concise English and Chinese summaries where possible.

## Workflow

1. Add validated source entries via the CLI helper (deduplicates automatically by URL & arXiv ID):
   ```bash
   python3 scripts/add_source.py --json-file new_source.json --rebuild
   ```
   Or edit `data/sources.json`, `data/tables.json`, and `data/atlas-meta.json` directly, then rebuild all derived datasets, Excel sheets, and visual plates:
   ```bash
   python3 scripts/export_data.py
   python3 scripts/generate_visuals.py
   ```
2. Run the automated validator (including optional live URL check for newly added frontier entries) before opening a PR:
   ```bash
   node scripts/check.mjs
   node scripts/check.mjs --check-urls --frontier-only
   ```
3. **AI-assisted maintenance:** Contributors using Copilot / Claude Code / Codex can invoke the bundled [`.github/skills/atlas-maintain/SKILL.md`](.github/skills/atlas-maintain/SKILL.md) skill to run end-to-end literature search, updates, and repository health audits.
4. Open a pull request describing the primary source and which section/pillar it updates.
