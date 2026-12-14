# Source Entry Schema Reference (`data/sources.json`)

Use this schema when preparing JSON input for `scripts/add_source.py`.

## Required Fields
| Field | Type | Rules |
|---|---|---|
| `title` | string | Exact title of paper, release, or technical report |
| `url` | string | Canonical `https://` primary source URL (arXiv abs, GitHub release/repo, or official blog) |
| `date` | string | ISO date: `YYYY-MM-DD` (preferred), `YYYY-MM`, or `YYYY` |
| `category` | string | Must be one of the 15 canonical Chinese category keys below |
| `summary` | string | Concise Chinese engineering summary (1–2 sentences) |

## Strongly Recommended Fields
| Field | Type | Rules |
|---|---|---|
| `summary_en` | string | Concise English engineering summary (displayed in EN Web Atlas) |
| `highlight` | string | Key empirical breakthrough or concrete metric (Chinese) |
| `metrics` | string | Compact scannable telemetry badge (e.g. `40–90 ms CXL fork; 4.69× speedup`) |
| `lab` | string | One of the 12 tracked lab names or `"Other"` |
| `org` | string | Institution / team / GitHub org |
| `type` | string | `Paper`, `Report`, `Blog`, `GitHub`, `Benchmark`, or `Docs` |
| `importance` | int | `1–5` (`5` = must-read structural milestone) |
| `components` | string | Semicolon-separated stack tags (`Sandbox; Rollout; Verifier/Reward; Harness; Weight Sync; Training Algorithm; Security/Monitoring; Environment Synthesis; Snapshot/Fork; Scheduler; Infrastructure`) |
| `domains` | string | Semicolon-separated domain tags (`Code/SWE; Terminal/CLI; Web/Search; GUI/Office; Science; Math; Tool-Use; Multimodal; General Agentic; Long-Horizon`) |
| `github` | string | Official GitHub repo URL if available |
| `arxiv` | string | Canonical `https://arxiv.org/abs/XXXX.XXXXX` URL if available |
| `stars` | string | Approximate GitHub stars string (e.g. `~18.4k`) |
| `frontier_add` | bool | Set `true` for post-baseline frontier additions |
| `edition_added` | string | `YYYY-MM-DD` edition date when added |

## Canonical `category` Keys (15)
- `RL训练框架` → RL Training Frameworks
- `前沿基模技术报告/博客` → Frontier Lab Reports & Blogs
- `代码/SWE环境` → Code & SWE Environments
- `Verifier/Reward设计` → Verifier & Reward Design
- `沙箱与执行基础设施` → Sandbox & Execution Infra
- `Reward Hacking与安全` → Reward Hacking & Security
- `环境合成与扩展` → Environment Synthesis & Scaling
- `Web/搜索/DeepResearch环境` → Web, Search & DeepResearch
- `游戏/推理谜题环境` → Games & Reasoning Puzzles
- `工具调用/MCP环境` → Tool-Use & MCP Environments
- `环境库/Gym/环境Hub` → Gym Libraries & Env Hubs
- `GUI/Computer-Use环境` → GUI & Computer-Use Envs
- `终端/CLI环境` → Terminal & CLI Environments
- `行业分析博客` → Industry & Market Analysis
- `综述` → Surveys & Overviews

## Tracked `lab` Values (12 + `Other`)
`DeepSeek`, `Qwen/Alibaba`, `MiniMax`, `Xiaomi MiMo`, `Kimi/Moonshot`, `GLM/Zhipu`, `ByteDance Seed`, `OpenAI`, `Anthropic`, `Google Gemini/DeepMind`, `xAI Grok`, `Meta Muse/MSL`, `Other`.
