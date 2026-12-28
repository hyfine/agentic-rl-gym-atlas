#!/usr/bin/env node
/**
 * Automated integrity, schema, portability & drift validator for Agentic RL Gym Atlas:
 * - Validates required files, JSON datasets, CSV parity & Excel workbook presence
 * - Checks zero hardcoded machine-local paths (/Users/, /home/, C:\Users\)
 * - Validates source schema (IDs, normalized URLs, arXiv IDs, dates, importance)
 * - Verifies cross-file consistency (atlas-meta.json, tables.json, CITATION.cff, README*, EVIDENCE.md)
 * - Verifies all local Markdown & HTML links and image/SVG/GIF assets exist
 * - Validates .github/skills/atlas-maintain/SKILL.md frontmatter
 * - Checks JS syntax of assets/app.mjs
 * - Optional: --check-urls [--frontier-only] to verify live external HTTP links
 */
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const args = new Set(process.argv.slice(2));
const checkUrls = args.has('--check-urls');
const frontierOnly = args.has('--frontier-only');

let errors = 0;

function fail(msg) {
  console.error('✗', msg);
  errors++;
}
function ok(msg) {
  console.log('✓', msg);
}
function warn(msg) {
  console.warn('⚠', msg);
}

// 1. Validate required files
const required = [
  'index.html', '.nojekyll', 'README.md', 'README.zh-CN.md',
  'LICENSE', 'CITATION.cff', 'EVIDENCE.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
  '.github/workflows/validate.yml', '.github/workflows/pages.yml',
  '.github/ISSUE_TEMPLATE/add-source.yml', '.github/ISSUE_TEMPLATE/bug-report.yml',
  '.github/PULL_REQUEST_TEMPLATE.md',
  '.github/skills/atlas-maintain/SKILL.md',
  '.github/skills/atlas-maintain/references/source-schema.md',
  'assets/mark.svg', 'assets/hero-flow.svg', 'assets/rollout-pulse.gif',
  'assets/architecture-5layer.svg', 'assets/rollout-lifecycle.svg',
  'assets/family-tree.svg', 'assets/swimlanes-labs.svg', 'assets/timeline-trajectory.svg',
  'assets/style.css', 'assets/app.mjs',
  'data/atlas-meta.json', 'data/sources.json', 'data/sources.csv',
  'data/tables.json', 'data/guide-sections.json',
  'docs/guide.en.md', 'docs/guide.zh-CN.md',
  'docs/frontier-trends.en.md', 'docs/frontier-trends.zh-CN.md',
  'docs/glossary.en.md', 'docs/glossary.zh-CN.md',
  'scripts/export_data.py', 'scripts/add_source.py', 'scripts/generate_visuals.py', 'scripts/check.mjs',
  'survey/Agentic_RL_Gym_Implementation_Guide.md',
  'survey/Agentic_RL_Gym_Sources.xlsx',
];
for (const rel of required) {
  const full = path.join(root, rel);
  if (!fs.existsSync(full)) fail(`Missing required file: ${rel}`);
  else if (rel !== '.nojekyll' && fs.statSync(full).size === 0) fail(`Empty file: ${rel}`);
}
ok(`Checked ${required.length} required files`);

// 2. Validate JSON data integrity & schema
const meta = JSON.parse(fs.readFileSync(path.join(root, 'data/atlas-meta.json'), 'utf8'));
const sources = JSON.parse(fs.readFileSync(path.join(root, 'data/sources.json'), 'utf8'));
const tables = JSON.parse(fs.readFileSync(path.join(root, 'data/tables.json'), 'utf8'));
const guide = JSON.parse(fs.readFileSync(path.join(root, 'data/guide-sections.json'), 'utf8'));

if (!meta.cutoff_date || !/^\d{4}-\d{2}-\d{2}$/.test(meta.cutoff_date)) {
  fail(`Invalid cutoff_date in data/atlas-meta.json: ${meta.cutoff_date}`);
}

if (!Array.isArray(sources) || sources.length < 320) fail(`Expected >=320 sources, got ${sources?.length}`);

const ids = new Set();
const dateRe = /^\d{4}(?:-\d{2}(?:-\d{2})?)?$/;
const normUrl = (u) => String(u || '').trim().replace(/\/+$/, '').replace(/^https?:\/\/(www\.)?/i, '').toLowerCase();
const urlMap = new Map();

for (const s of sources) {
  if (!s.id || !s.title || !s.url) fail(`Incomplete source row: ${JSON.stringify(s).slice(0, 80)}`);
  if (ids.has(s.id)) fail(`Duplicate source ID: ${s.id}`);
  ids.add(s.id);
  if (s.date && !dateRe.test(s.date)) fail(`Invalid date on ${s.id}: ${s.date}`);
  if (!/^https?:\/\//.test(s.url)) fail(`Invalid URL on ${s.id}: ${s.url}`);
  if (typeof s.importance !== 'number' || s.importance < 1 || s.importance > 5) {
    fail(`Invalid importance on ${s.id}: ${s.importance}`);
  }
  const nu = normUrl(s.url);
  if (urlMap.has(nu)) {
    // Allow intentional distinct entries only if flagged, otherwise warn/fail on exact URL dupes in frontier_add
    if (s.frontier_add) fail(`Duplicate URL in frontier source ${s.id} (matches ${urlMap.get(nu)}): ${s.url}`);
  } else {
    urlMap.set(nu, s.id);
  }
}
ok(`Validated ${sources.length} unique sources (${sources.filter((s) => s.frontier_add).length} Q4 frontier additions)`);

const tablePrimaryKey = {
  labs: '前沿团队',
  frameworks: '框架',
  sandboxes: '系统/工作',
  domain_envs: '环境',
  verifiers: 'Verifier 类型',
  hacking: '类别',
};
for (const [key, pk] of Object.entries(tablePrimaryKey)) {
  if (!Array.isArray(tables[key]) || tables[key].length === 0) {
    fail(`Empty table: ${key}`);
    continue;
  }
  const seenKeys = new Set();
  for (const row of tables[key]) {
    const val = String(row[pk] || '').trim().toLowerCase();
    if (!val) fail(`Missing primary key "${pk}" in tables.${key}`);
    else if (seenKeys.has(val)) fail(`Duplicate row "${row[pk]}" in tables.${key}`);
    seenKeys.add(val);
  }
}
ok(`Validated 6 comparison tables (labs=${tables.labs.length}, frameworks=${tables.frameworks.length}, sandboxes=${tables.sandboxes.length}, domains=${tables.domain_envs.length}, verifiers=${tables.verifiers.length}, hacking=${tables.hacking.length})`);

if (!Array.isArray(guide.chapters) || guide.chapters.length < 13) fail(`Expected >=13 guide chapters, got ${guide.chapters?.length}`);
ok(`Validated ${guide.chapters.length} guide chapters`);

// 3. Cross-file consistency (SSOT sync checks)
if (tables.stats?.total !== sources.length) {
  fail(`Stats mismatch: tables.json stats.total=${tables.stats?.total} != sources.json length=${sources.length}`);
}
if (tables.stats?.cutoff_date !== meta.cutoff_date) {
  fail(`Cutoff mismatch: tables.json stats.cutoff_date=${tables.stats?.cutoff_date} != atlas-meta.json ${meta.cutoff_date}`);
}

// Verify CSV row count matches sources.json (handles multiline quoted fields accurately)
function countCsvRecords(csvText) {
  let rows = 0;
  let inQuotes = false;
  let hasContent = false;
  for (let i = 0; i < csvText.length; i++) {
    const ch = csvText[i];
    if (ch === '"') {
      if (inQuotes && csvText[i + 1] === '"') i++;
      else inQuotes = !inQuotes;
      hasContent = true;
    } else if ((ch === '\n' || ch === '\r') && !inQuotes) {
      if (ch === '\r' && csvText[i + 1] === '\n') i++;
      if (hasContent) { rows++; hasContent = false; }
    } else {
      hasContent = true;
    }
  }
  if (hasContent) rows++;
  return Math.max(0, rows - 1); // exclude header
}
const csvRows = countCsvRecords(fs.readFileSync(path.join(root, 'data/sources.csv'), 'utf8'));
if (csvRows !== sources.length) {
  fail(`CSV parity mismatch: data/sources.csv has ${csvRows} data rows != sources.json ${sources.length}`);
}

const citationText = fs.readFileSync(path.join(root, 'CITATION.cff'), 'utf8');
if (!citationText.includes(`date-released: "${meta.cutoff_date}"`)) {
  fail(`CITATION.cff date-released does not match atlas-meta.json (${meta.cutoff_date})`);
}

const countRe = new RegExp(`(?<![\\d.])${sources.length}(?![\\d.])`);
for (const docRel of ['README.md', 'README.zh-CN.md', 'EVIDENCE.md', 'index.html', 'survey/Agentic_RL_Gym_Implementation_Guide.md']) {
  const txt = fs.readFileSync(path.join(root, docRel), 'utf8');
  if (!countRe.test(txt)) {
    fail(`${docRel} does not mention current source count (${sources.length})`);
  }
  if (!txt.includes(meta.cutoff_date)) {
    fail(`${docRel} does not mention current cutoff date (${meta.cutoff_date})`);
  }
}
const indexHtmlTxt = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
if (!new RegExp(`\\b${tables.sandboxes.length}\\s+SANDBOXES`, 'i').test(indexHtmlTxt)) {
  fail(`index.html sandbox count does not match data/tables.json (${tables.sandboxes.length})`);
}
const evidenceTxt = fs.readFileSync(path.join(root, 'EVIDENCE.md'), 'utf8');
for (const [label, n] of [
  ['sandboxes', tables.sandboxes.length],
  ['domain environments', tables.domain_envs.length],
  ['verifier taxonomy', tables.verifiers.length],
  ['reward-hacking cases', tables.hacking.length],
]) {
  if (!evidenceTxt.includes(`${label} (${n})`)) {
    fail(`EVIDENCE.md ${label} count does not match data/tables.json (${n})`);
  }
}
ok(`Verified SSOT consistency across JSON, CSV, CITATION.cff, index.html, README*, EVIDENCE.md & Guide (${sources.length} sources, cutoff ${meta.cutoff_date})`);

// 4. Portability check: zero hardcoded machine-local paths
const localPathRe = /(?:\/Users\/[A-Za-z0-9._-]+\/|\/home\/[A-Za-z0-9._-]+\/|[A-Z]:\\Users\\[A-Za-z0-9._-]+\\)/;
const scanFiles = [
  'README.md', 'README.zh-CN.md', 'EVIDENCE.md', 'CONTRIBUTING.md', 'CHANGELOG.md', 'index.html',
  'assets/app.mjs', 'assets/style.css',
  'scripts/export_data.py', 'scripts/add_source.py', 'scripts/generate_visuals.py',
  'docs/guide.en.md', 'docs/guide.zh-CN.md',
  'docs/frontier-trends.en.md', 'docs/frontier-trends.zh-CN.md',
  'docs/glossary.en.md', 'docs/glossary.zh-CN.md',
  '.github/skills/atlas-maintain/SKILL.md',
  '.github/workflows/validate.yml', '.github/workflows/pages.yml',
];
for (const rel of scanFiles) {
  const full = path.join(root, rel);
  if (!fs.existsSync(full)) continue;
  const txt = fs.readFileSync(full, 'utf8');
  const m = txt.match(localPathRe);
  if (m) fail(`Hardcoded local user path found in ${rel}: ${m[0]}`);
}
ok(`Verified zero hardcoded local paths across ${scanFiles.length} repository files`);

// 5. Validate local relative links in README, docs, skill & index.html
const mdFiles = [
  'README.md', 'README.zh-CN.md', 'EVIDENCE.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
  'docs/guide.en.md', 'docs/guide.zh-CN.md',
  'docs/frontier-trends.en.md', 'docs/frontier-trends.zh-CN.md',
  'docs/glossary.en.md', 'docs/glossary.zh-CN.md',
  '.github/skills/atlas-maintain/SKILL.md',
  'index.html',
];
const linkRe = /!?\[[^\]]*\]\(([^)]+)\)|(?:src|href)="([^"]+)"/g;
let linkCount = 0;
for (const rel of mdFiles) {
  const full = path.join(root, rel);
  const text = fs.readFileSync(full, 'utf8');
  let m;
  while ((m = linkRe.exec(text))) {
    const target = (m[1] || m[2] || '').trim();
    if (!target || target.startsWith('http://') || target.startsWith('https://') || target.startsWith('#') || target.startsWith('mailto:') || target.startsWith('data:')) continue;
    const clean = target.split('#')[0].split('?')[0];
    if (!clean) continue;
    linkCount++;
    const resolved = path.resolve(path.dirname(full), clean);
    if (!fs.existsSync(resolved)) fail(`Broken local link in ${rel}: ${target}`);
  }
}
ok(`Verified ${linkCount} local links/assets across ${mdFiles.length} files`);

// 6. Validate SVGs are well-formed XML fragments
for (const svgName of fs.readdirSync(path.join(root, 'assets')).filter((f) => f.endsWith('.svg'))) {
  const txt = fs.readFileSync(path.join(root, 'assets', svgName), 'utf8');
  if (!txt.includes('<svg') || !txt.includes('</svg>')) fail(`Malformed SVG: ${svgName}`);
}
ok('Verified all SVG plates');

// 7. Validate skill frontmatter
const skillTxt = fs.readFileSync(path.join(root, '.github/skills/atlas-maintain/SKILL.md'), 'utf8');
if (!/^---\n[\s\S]*?\bname:\s*atlas-maintain\b[\s\S]*?\bdescription:\s*.+[\s\S]*?\n---/.test(skillTxt)) {
  fail('Invalid YAML frontmatter in .github/skills/atlas-maintain/SKILL.md');
} else {
  ok('Validated .github/skills/atlas-maintain/SKILL.md frontmatter');
}

// 8. Check JS syntax with node --check
try {
  execFileSync(process.execPath, ['--check', path.join(root, 'assets/app.mjs')], { stdio: 'pipe' });
  ok('assets/app.mjs syntax valid');
} catch (err) {
  fail(`JS syntax error in assets/app.mjs: ${err.stderr?.toString() || err.message}`);
}

// 9. Optional live URL verification (--check-urls [--frontier-only])
if (checkUrls) {
  const targets = frontierOnly ? sources.filter((s) => s.frontier_add) : sources;
  console.log(`\nChecking ${targets.length} external URLs (concurrency=8)...`);
  let idx = 0;
  let bad = 0;
  const worker = async () => {
    while (idx < targets.length) {
      const s = targets[idx++];
      try {
        let res = await fetch(s.url, { method: 'HEAD', redirect: 'follow', signal: AbortSignal.timeout(12000) });
        if (res.status === 405 || res.status === 403) {
          res = await fetch(s.url, { method: 'GET', redirect: 'follow', signal: AbortSignal.timeout(12000) });
        }
        if (res.status >= 400) {
          warn(`HTTP ${res.status} on ${s.id}: ${s.url}`);
          bad++;
        }
      } catch (err) {
        warn(`Network error on ${s.id} (${s.url}): ${err.message}`);
        bad++;
      }
    }
  };
  await Promise.all(Array.from({ length: 8 }, worker));
  if (bad > 0) warn(`URL check completed with ${bad} non-2xx/network warning(s) out of ${targets.length}`);
  else ok(`All ${targets.length} checked external URLs responded with 2xx/3xx`);
}

if (errors > 0) {
  console.error(`\nFailed with ${errors} error(s).`);
  process.exit(1);
}
console.log('\nAll Agentic RL Gym Atlas checks passed!');
