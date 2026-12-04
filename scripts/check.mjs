#!/usr/bin/env node
/**
 * Automated integrity check for Agentic RL Gym Atlas:
 * - Validates JSON datasets (sources, tables, guide chapters)
 * - Verifies all local Markdown & HTML links and image/SVG/GIF assets exist
 * - Checks JS syntax of assets/app.mjs
 */
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
let errors = 0;

function fail(msg) {
  console.error('✗', msg);
  errors++;
}
function ok(msg) {
  console.log('✓', msg);
}

// 1. Validate required files
const required = [
  'index.html', '.nojekyll', 'README.md', 'README.zh-CN.md',
  'LICENSE', 'CITATION.cff', 'EVIDENCE.md', 'CONTRIBUTING.md',
  'assets/mark.svg', 'assets/hero-flow.svg', 'assets/rollout-pulse.gif',
  'assets/architecture-5layer.svg', 'assets/rollout-lifecycle.svg',
  'assets/family-tree.svg', 'assets/swimlanes-labs.svg', 'assets/timeline-trajectory.svg',
  'assets/style.css', 'assets/app.mjs',
  'data/sources.json', 'data/sources.csv', 'data/tables.json', 'data/guide-sections.json',
  'docs/guide.en.md', 'docs/guide.zh-CN.md',
  'docs/frontier-trends.en.md', 'docs/frontier-trends.zh-CN.md',
  'docs/glossary.en.md', 'docs/glossary.zh-CN.md',
  'survey/Agentic_RL_Gym_Implementation_Guide.md',
  'survey/Agentic_RL_Gym_Sources.xlsx',
];
for (const rel of required) {
  const full = path.join(root, rel);
  if (!fs.existsSync(full)) fail(`Missing required file: ${rel}`);
  else if (rel !== '.nojekyll' && fs.statSync(full).size === 0) fail(`Empty file: ${rel}`);
}
ok(`Checked ${required.length} required files`);

// 2. Validate JSON data integrity
const sources = JSON.parse(fs.readFileSync(path.join(root, 'data/sources.json'), 'utf8'));
const tables = JSON.parse(fs.readFileSync(path.join(root, 'data/tables.json'), 'utf8'));
const guide = JSON.parse(fs.readFileSync(path.join(root, 'data/guide-sections.json'), 'utf8'));

if (!Array.isArray(sources) || sources.length < 320) fail(`Expected >=320 sources, got ${sources?.length}`);
const ids = new Set();
for (const s of sources) {
  if (!s.id || !s.title || !s.url) fail(`Incomplete source row: ${JSON.stringify(s).slice(0, 80)}`);
  if (ids.has(s.id)) fail(`Duplicate source ID: ${s.id}`);
  ids.add(s.id);
}
ok(`Validated ${sources.length} unique sources (${sources.filter((s) => s.frontier_add).length} Q4 frontier additions)`);

for (const key of ['labs', 'frameworks', 'sandboxes', 'domain_envs', 'verifiers', 'hacking']) {
  if (!Array.isArray(tables[key]) || tables[key].length === 0) fail(`Empty table: ${key}`);
}
ok(`Validated 6 comparison tables (labs=${tables.labs.length}, frameworks=${tables.frameworks.length}, sandboxes=${tables.sandboxes.length})`);

if (!Array.isArray(guide.chapters) || guide.chapters.length < 13) fail(`Expected >=13 guide chapters, got ${guide.chapters?.length}`);
ok(`Validated ${guide.chapters.length} guide chapters`);

// 3. Validate local relative links in README & docs
const mdFiles = [
  'README.md', 'README.zh-CN.md', 'EVIDENCE.md', 'CONTRIBUTING.md',
  'docs/guide.en.md', 'docs/guide.zh-CN.md',
  'docs/frontier-trends.en.md', 'docs/frontier-trends.zh-CN.md',
  'docs/glossary.en.md', 'docs/glossary.zh-CN.md',
];
const linkRe = /!?\[[^\]]*\]\(([^)]+)\)|(?:src|href)="([^"]+)"/g;
let linkCount = 0;
for (const rel of mdFiles) {
  const full = path.join(root, rel);
  const text = fs.readFileSync(full, 'utf8');
  let m;
  while ((m = linkRe.exec(text))) {
    const target = (m[1] || m[2] || '').trim();
    if (!target || target.startsWith('http://') || target.startsWith('https://') || target.startsWith('#') || target.startsWith('mailto:')) continue;
    const clean = target.split('#')[0].split('?')[0];
    if (!clean) continue;
    linkCount++;
    const resolved = path.resolve(path.dirname(full), clean);
    if (!fs.existsSync(resolved)) fail(`Broken local link in ${rel}: ${target}`);
  }
}
ok(`Verified ${linkCount} local links/assets across ${mdFiles.length} Markdown files`);

// 4. Validate SVGs are well-formed XML fragments
for (const svgName of fs.readdirSync(path.join(root, 'assets')).filter((f) => f.endsWith('.svg'))) {
  const txt = fs.readFileSync(path.join(root, 'assets', svgName), 'utf8');
  if (!txt.includes('<svg') || !txt.includes('</svg>')) fail(`Malformed SVG: ${svgName}`);
}
ok('Verified all SVG plates');

// 5. Check JS syntax with node --check
try {
  execFileSync(process.execPath, ['--check', path.join(root, 'assets/app.mjs')], { stdio: 'pipe' });
  ok('assets/app.mjs syntax valid');
} catch (err) {
  fail(`JS syntax error in assets/app.mjs: ${err.stderr?.toString() || err.message}`);
}

if (errors > 0) {
  console.error(`\nFailed with ${errors} error(s).`);
  process.exit(1);
}
console.log('\nAll Agentic RL Gym Atlas checks passed!');
