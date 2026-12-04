# Contributing to Agentic RL Gym Atlas

Contributions are welcome — especially new verified environments, sandbox infrastructure papers, rollout engine benchmarks, verifier designs, and documented reward-hacking postmortems.

## What Makes a Strong Addition

1. **Primary source required:** Link to an arXiv preprint, official blog, system card, or public GitHub repository. Clearly flag any secondary reporting.
2. **Concrete engineering facts:** Include measurable metrics (concurrency, boot/fork latency, task count, pass@k / pass^k, or reward-hacking incidence) rather than marketing claims.
3. **Bilingual clarity:** Keep titles exact in their original language; provide concise English and Chinese summaries where possible.

## Workflow

1. Add or update entries in `scripts/export_data.py` (or directly in `data/sources.json` & `data/tables.json`).
2. Regenerate visual plates if timeline or table counts change:
   ```bash
   python3 scripts/generate_visuals.py
   ```
3. Run the automated validator before opening a PR:
   ```bash
   node scripts/check.mjs
   ```
4. Open a pull request describing the primary source and which section/pillar it updates.
