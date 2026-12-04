#!/usr/bin/env python3
"""Build structured JSON/CSV datasets, updated Excel workbook, and guide chapters
for Agentic RL Gym Atlas from 01_gym_all baseline materials + Oct-Dec 2026 frontier updates.
"""
from __future__ import annotations

import csv
import json
import re
import shutil
from collections import Counter
from pathlib import Path
import openpyxl

SRC_DIR = Path("/Users/hyfine/code/infra/01_gym_all")
REPO_DIR = SRC_DIR / "agentic-rl-gym-atlas"
SRC_XLSX = SRC_DIR / "Agentic_RL_Gym_Sources.xlsx"
SRC_GUIDE = SRC_DIR / "Agentic_RL_Gym_Implementation_Guide.md"
OUT_XLSX = REPO_DIR / "survey" / "Agentic_RL_Gym_Sources.xlsx"
OUT_GUIDE = REPO_DIR / "survey" / "Agentic_RL_Gym_Implementation_Guide.md"
DATA_DIR = REPO_DIR / "data"

CAT_EN = {
    "RL训练框架": "RL Training Frameworks",
    "前沿基模技术报告/博客": "Frontier Lab Reports & Blogs",
    "代码/SWE环境": "Code & SWE Environments",
    "Verifier/Reward设计": "Verifier & Reward Design",
    "沙箱与执行基础设施": "Sandbox & Execution Infra",
    "Reward Hacking与安全": "Reward Hacking & Security",
    "环境合成与扩展": "Environment Synthesis & Scaling",
    "Web/搜索/DeepResearch环境": "Web, Search & DeepResearch",
    "游戏/推理谜题环境": "Games & Reasoning Puzzles",
    "工具调用/MCP环境": "Tool-Use & MCP Environments",
    "环境库/Gym/环境Hub": "Gym Libraries & Env Hubs",
    "GUI/Computer-Use环境": "GUI & Computer-Use Envs",
    "终端/CLI环境": "Terminal & CLI Environments",
    "行业分析博客": "Industry & Market Analysis",
    "综述": "Surveys & Overviews",
}

FRONTIER_ADDITIONS = [
    {
        "id": "S310",
        "category": "Verifier/Reward设计",
        "date": "2026-11-25",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "arXiv 2611.34132 Authors",
        "type": "Paper",
        "title": "Agent-as-a-Verifier: From Scores to Evidence for General Verification",
        "summary": "提出基于形式化方法启发的 claim-obligation-certificate 协议的角色分离多智能体验证系统，从标量打分转向可审计证据证书。",
        "summary_en": "Role-separated multi-agent verification via a formal-methods-inspired claim-obligation-certificate protocol, shifting from opaque scalar scores to auditable evidence certificates.",
        "highlight": "在 Terminal-Bench 2.1、FrontierMath 与 CyberGym 上刷新验证精度，并能识别欺骗基准评估器的 reward-hacking 解法。",
        "components": "Verifier/Reward; Security/Monitoring",
        "domains": "Terminal/CLI; Math; Cybersecurity",
        "metrics": "SOTA on Terminal-Bench 2.1; catches evaluator-deceiving reward hacks",
        "stars": None,
        "importance": 5,
        "url": "https://arxiv.org/abs/2611.34132",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2611.34132",
    },
    {
        "id": "S311",
        "category": "前沿基模技术报告/博客",
        "date": "2026-11-23",
        "year": 2026,
        "quarter": "Q4",
        "lab": "GLM/Zhipu",
        "org": "Zhipu AI (Z.ai)",
        "type": "Blog",
        "title": "GLM-5.4: Looped 750B Multimodal Agentic Engineering Model",
        "summary": "智谱 750B 循环 Transformer 旗舰（28 层双遍执行、1M 上下文、128K 输出、原生视觉），依托 slime 与 Harbor 终端环境完成大规模异步编程与 agentic RL。",
        "summary_en": "Zhipu AI's 750B looped Transformer (28 layers executed twice, 1M context, 128K output, native vision), trained with slime and thousands of Harbor-packaged terminal environments.",
        "highlight": "在 200 项真实编码任务上对 GLM-5.3 胜率 51.1% vs 23.1%，展示了循环深度与异步编码 Gym 的协同收益。",
        "components": "Rollout; Training Algorithm; Environment",
        "domains": "Code/SWE; Terminal/CLI; Multimodal",
        "metrics": "750B looped (28×2 layers); 1M ctx; 128K out; 51.1% win rate vs GLM-5.3",
        "stars": None,
        "importance": 5,
        "url": "https://z.ai/blog/glm-5.4",
        "github": None,
        "arxiv": None,
    },
    {
        "id": "S312",
        "category": "RL训练框架",
        "date": "2026-11-20",
        "year": 2026,
        "quarter": "Q4",
        "lab": "ByteDance Seed",
        "org": "verl-project / ByteDance Seed",
        "type": "Blog",
        "title": "Laminar: Scalable RL Through Full Decoupling, Fine-grained Asynchrony, and Fault Tolerance",
        "summary": "verl 生态发布的完全解耦、细粒度异步且容错的 RL 运行时，首个在开源框架中同时支持高效版本一致 rollout 与版本混合 partial rollout 的系统。",
        "summary_en": "Fully decoupled, fine-grained asynchronous and fault-tolerant RL runtime in verl; first open-source framework enabling efficient version-consistent rollout alongside version-mixed partial rollout.",
        "highlight": "无需在全局权重同步边界打断在途轨迹或重复 prefill，副本独立滚动更新权重，同时支持并发多检查点评测。",
        "components": "Rollout; Weight Sync; Training Algorithm",
        "domains": "General Agentic; Code/SWE; Long-Horizon",
        "metrics": "Version-consistent rollout with zero mid-trajectory re-prefill",
        "stars": None,
        "importance": 5,
        "url": "https://verl-project.github.io/posts/2026-11-20-laminar/",
        "github": "https://github.com/verl-project/verl",
        "arxiv": None,
    },
    {
        "id": "S313",
        "category": "代码/SWE环境",
        "date": "2026-11-20",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "arXiv 2611.25658 Authors",
        "type": "Paper",
        "title": "SiliconGym: A Versatile Reinforcement Learning Environment for Agentic EDA",
        "summary": "首个面向硬件设计与验证（EDA）的跨任务、跨工具链（Yosys/OpenSTA 与商业 Genus）Agentic RL Gym，采用流式奖励分发消除批等待。",
        "summary_en": "First cross-task, cross-toolchain agentic RL gym for hardware design and verification (Yosys/OpenSTA & commercial Genus), using streaming reward dispatch.",
        "highlight": "流式提交将生成+奖励总耗时从 115.3s 降至 90.0s（-21.9%），单样本桥接等待从 6.09s 压至 0.17s。",
        "components": "Environment; Verifier/Reward; Rollout",
        "domains": "Hardware/EDA; Code/SWE",
        "metrics": "-21.9% wall time (115.3s -> 90.0s); bridge wait 6.09s -> 0.17s",
        "stars": None,
        "importance": 4,
        "url": "https://arxiv.org/abs/2611.25658",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2611.25658",
    },
    {
        "id": "S314",
        "category": "行业分析博客",
        "date": "2026-11-18",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "AI Evals",
        "type": "Blog",
        "title": "RL Gyms Compared (Nov 2026): OpenEnv 0.13, NeMo Gym 0.7, Verifiers 0.4.1, Harbor 0.26 & Managed RFT Sunset",
        "summary": "系统横评 2026 年 11 月六大开源 RL Gym（OpenEnv 0.13.0、NeMo Gym 0.7.0、verifiers 0.4.1、Harbor 0.26.0、Gymnasium 1.4.0、Reasoning Gym）与托管 RFT 退潮趋势。",
        "summary_en": "Head-to-head comparison of the six major open RL gyms as of Nov 2026 (OpenEnv 0.13, NeMo Gym 0.7, verifiers 0.4.1, Harbor 0.26, Gymnasium 1.4, Reasoning Gym) plus the sunset of OpenAI & Fireworks managed RFT.",
        "highlight": "Prime Intellect 报告 2,500+ 环境与 400+ 贡献者；OpenAI 停列 RFT、Fireworks 移除托管 RFT，开源自托管 Gym 栈全面收敛到 Harbor + OpenEnv + NeMo Gym。",
        "components": "Environment; Interface; Ecosystem",
        "domains": "General Agentic; Terminal/CLI; Code/SWE",
        "metrics": "OpenEnv 0.13.0; NeMo Gym 0.7.0; Harbor 0.26.0; Prime 2,500+ envs",
        "stars": None,
        "importance": 5,
        "url": "https://www.aievals.co/learn/rl-environments/rl-gyms-compared",
        "github": None,
        "arxiv": None,
    },
    {
        "id": "S315",
        "category": "RL训练框架",
        "date": "2026-11-18",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "arXiv 2611.18533 Authors",
        "type": "Paper",
        "title": "ModHarness-RL: Recasting Harnesses as Learnable and Evolving Programs for Agentic RL",
        "summary": "将 Agent Harness 拆分为可学习、可演化的 Compression（上下文压缩）与 Steering（策略引导）程序，在 GRPO 在线训练中与模型协同演化。",
        "summary_en": "Recasts the agentic RL harness into learnable Compression and Steering programs co-evolved online from trajectory experience alongside GRPO.",
        "highlight": "在 CodeSearch 上比固定 harness 基线提升 14%–24%，并超越 memory/skill/prompt 演化基线 5%–12%，突破“固定 harness”范式。",
        "components": "Harness; Training Algorithm",
        "domains": "Code/SWE; Embodied/Text; SQL/Tool",
        "metrics": "+14% to +24% on CodeSearch vs fixed harness; +5% to +12% vs evolution baselines",
        "stars": None,
        "importance": 5,
        "url": "https://arxiv.org/abs/2611.18533",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2611.18533",
    },
    {
        "id": "S316",
        "category": "环境库/Gym/环境Hub",
        "date": "2026-11-16",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "NVIDIA",
        "type": "GitHub",
        "title": "NeMo Gym v0.6–v0.7 & OpenSandbox Restricted Verification",
        "summary": "NeMo Gym 新增外部 harness 直连 RL（保留精确 token ID）、Switchyard 路由评估、Environment Server 统一会话管理，并落地 OpenSandbox 全生命周期隔离验证。",
        "summary_en": "NeMo Gym v0.6–v0.7 adds token-exact external harness RL, Switchyard routing eval, Environment Server lifecycle orchestration, and full-lifecycle OpenSandbox restricted verifier policies.",
        "highlight": "支持 7 种沙箱与 20+ 开箱 harness（Codex/Claude Code/OpenCode/OpenClaw/Pi/Hermes），NeMo RL 0.8.0 将其设为默认评测与分组 pass@k 验证路径。",
        "components": "Environment; Harness; Sandbox; Verifier/Reward",
        "domains": "General Agentic; Code/SWE; Science; GUI",
        "metrics": "7 sandbox backends; 20+ harnesses; 70+ envs; NeMo RL 0.8.0 default",
        "stars": None,
        "importance": 5,
        "url": "https://github.com/NVIDIA-NeMo/Gym/releases",
        "github": "https://github.com/NVIDIA-NeMo/Gym",
        "arxiv": None,
    },
    {
        "id": "S317",
        "category": "沙箱与执行基础设施",
        "date": "2026-10-29",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "Amazon",
        "type": "Paper",
        "title": "Sandman: Building and Operating Sandboxes for Agentic Reinforcement Learning on Shared Kubernetes",
        "summary": "Amazon 在共享 Kubernetes 集群上构建并运营的生产级 Agentic RL 沙箱服务：将轻量守护进程挂载进未修改的任务镜像，负责创建、就绪与回收。",
        "summary_en": "Amazon's production agentic RL sandbox service on shared Kubernetes: mounts a lightweight daemon into unmodified task images with full lifecycle and persistence management.",
        "highlight": "压测同时承载 11,858 个并发沙箱；2026 年 10 月四次 SWE-bench Verified 生产训练合计创建 310 万个沙箱。",
        "components": "Sandbox; Infrastructure",
        "domains": "Code/SWE; Tool-Use",
        "metrics": "11,858 concurrent sandboxes; 3.1M sandboxes in Oct 2026 across 4 SWE runs",
        "stars": None,
        "importance": 5,
        "url": "https://arxiv.org/abs/2610.39711",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2610.39711",
    },
    {
        "id": "S318",
        "category": "RL训练框架",
        "date": "2026-10-29",
        "year": 2026,
        "quarter": "Q4",
        "lab": "ByteDance Seed",
        "org": "verl-project",
        "type": "Blog",
        "title": "VeRL-Omni v0.3.0: Async Training and Broader Multimodal Post-Training",
        "summary": "将全异步与独立池异步（Separate-Async）RL 扩展到图像、视频、音频与多模态理解，并在回放池偏低时动态借调共置 actor 副本参与 rollout。",
        "summary_en": "Extends fully async and separate-async RL across image, video, audio, and multimodal tasks with dynamic hybrid rollout switching when the replay buffer runs low.",
        "highlight": "统一文本/音频/视觉多模态后训练的生成、奖励评估、策略更新与权重同步流水线。",
        "components": "Rollout; Weight Sync; Multimodal",
        "domains": "Multimodal; GUI/Computer-Use",
        "metrics": "Separate-async GPU pools + dynamic actor borrowing",
        "stars": None,
        "importance": 4,
        "url": "https://verl-project.github.io/posts/2026-10-29-verl-omni-v0-3-0/",
        "github": "https://github.com/verl-project/verl",
        "arxiv": None,
    },
    {
        "id": "S319",
        "category": "Verifier/Reward设计",
        "date": "2026-10-22",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "arXiv 2610.22448 Authors",
        "type": "Paper",
        "title": "Lean4AgenticRL: Advancing Agentic RL with Verifiable Multi-level Process Rewards",
        "summary": "通过 Lean 谓词形式化验证工作流阶段与底层工具调用，提出工作流阶段归一化 GRPO，并仅惩罚无效步数以避免刷步数 reward hacking。",
        "summary_en": "Formalizes agent workflows into Lean predicates to deliver verifiable mid-level stage and low-level tool-call process rewards with workflow-stage-normalized GRPO.",
        "highlight": "LAR-27B 在 Terminal-Bench 2.1 达到 77.3%；将 DeepSeek-V4-Flash-304B 从 67.3% 提至 72.9%（+5.6%），Qwen-3.5-9B 在 TB2.0 提升 +8.0%。",
        "components": "Verifier/Reward; Training Algorithm",
        "domains": "Terminal/CLI; Code/SWE",
        "metrics": "LAR-27B 77.3% on Terminal-Bench 2.1; +5.6% on DS-V4-Flash; +8.0% on Qwen-3.5-9B",
        "stars": None,
        "importance": 5,
        "url": "https://arxiv.org/abs/2610.22448",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2610.22448",
    },
    {
        "id": "S320",
        "category": "前沿基模技术报告/博客",
        "date": "2026-10-17",
        "year": 2026,
        "quarter": "Q4",
        "lab": "DeepSeek",
        "org": "DeepSeek-AI",
        "type": "Report",
        "title": "DeepSeek-V4.1 Flash + Fully Decoupled DSec Rollout & Cloud Bursting",
        "summary": "DeepSeek-V4.1 起彻底解耦 GPU 训练器与 rollout 执行：DSec 同时托管脚手架无关的 worker 容器与沙箱，GPU 被抢占后零重放直连恢复，并支持 80% 阈值云上 200 VM 溢出。",
        "summary_en": "DeepSeek-V4.1 fully decouples GPU trainers via async RPC to DSec hosting both scaffold-agnostic worker containers and sandboxes (zero-replay preemption recovery) plus 200-VM cloud bursting above 80% on-prem utilization.",
        "highlight": "DeepSeek-V4.1-Flash (1017, 552B+196B Engram) 在 Terminal-Bench 2.1 达到 90.6% 开源最高纪录。",
        "components": "Sandbox; Rollout; Infrastructure",
        "domains": "Terminal/CLI; Code/SWE; General Agentic",
        "metrics": "90.6% Terminal-Bench 2.1 (open-weight); 200-VM cloud burst (30% peak overflow)",
        "stars": None,
        "importance": 5,
        "url": "https://jianyuh.github.io/infra/rl/2026/09/25/DeepSeek-DSec-Sandbox-Infrastructure-Agentic-RL.html",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2609.22978",
    },
    {
        "id": "S321",
        "category": "环境合成与扩展",
        "date": "2026-10-08",
        "year": 2026,
        "quarter": "Q4",
        "lab": "Other",
        "org": "arXiv 2610.23946 Authors",
        "type": "Paper",
        "title": "How Data Scales in Agentic Reinforcement Learning: Laws and Synthesis Strategies",
        "summary": "打破预训练单维 token 缩放假设，将 Agentic RL 数据拆解为环境（Environment）、任务（Task）、轨迹（Trajectory）三维结构化设计空间并系统拟合缩放律。",
        "summary_en": "Decomposes agentic RL data into structured environment, task, and trajectory axes and empirically establishes scaling laws across model sizes, families, domains, PPO and GRPO.",
        "highlight": "跨所有模型规模、家族、领域和算法，缩放指数严格满足 Environment > Task > Trajectory——为“环境是第一瓶颈”给出定量定律。",
        "components": "Environment Synthesis; Scaling Laws",
        "domains": "General Agentic; Code/SWE; Tool-Use",
        "metrics": "Scaling exponent order: environment > task > trajectory across PPO & GRPO",
        "stars": None,
        "importance": 5,
        "url": "https://arxiv.org/abs/2610.23946",
        "github": None,
        "arxiv": "https://arxiv.org/abs/2610.23946",
    },
]


def clean(val):
    if val is None:
        return ""
    return str(val).strip()


def export_sources():
    wb = openpyxl.load_workbook(SRC_XLSX, data_only=True)
    ws = wb["全部来源 All Sources"]
    rows = list(ws.iter_rows(values_only=True))
    sources = []
    for r in rows[3:]:
        if not r or not r[0]:
            continue
        cat = clean(r[1])
        sources.append(
            {
                "id": clean(r[0]),
                "category": cat,
                "category_en": CAT_EN.get(cat, cat),
                "date": clean(r[2]),
                "year": int(r[3]) if str(r[3]).isdigit() else 0,
                "quarter": clean(r[4]),
                "lab": clean(r[5]) or "Other",
                "org": clean(r[6]),
                "type": clean(r[7]),
                "title": clean(r[8]),
                "summary": clean(r[9]),
                "highlight": clean(r[10]),
                "components": clean(r[11]),
                "domains": clean(r[12]),
                "metrics": clean(r[13]),
                "stars": clean(r[14]),
                "importance": int(r[15]) if str(r[15]).isdigit() else 3,
                "url": clean(r[16]),
                "github": clean(r[17]),
                "arxiv": clean(r[18]),
                "frontier_add": False,
            }
        )

    for item in FRONTIER_ADDITIONS:
        sources.append(
            {
                "id": item["id"],
                "category": item["category"],
                "category_en": CAT_EN.get(item["category"], item["category"]),
                "date": item["date"],
                "year": item["year"],
                "quarter": item["quarter"],
                "lab": item["lab"],
                "org": item["org"],
                "type": item["type"],
                "title": item["title"],
                "summary": item["summary"],
                "summary_en": item.get("summary_en", ""),
                "highlight": item["highlight"],
                "components": item["components"],
                "domains": item["domains"],
                "metrics": item["metrics"],
                "stars": item["stars"] or "",
                "importance": item["importance"],
                "url": item["url"],
                "github": item["github"] or "",
                "arxiv": item["arxiv"] or "",
                "frontier_add": True,
            }
        )

    # Sort newest first for library convenience while preserving IDs
    sources_sorted = sorted(sources, key=lambda x: (x["date"], x["id"]), reverse=True)

    # Export JSON
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_DIR / "sources.json", "w", encoding="utf-8") as f:
        json.dump(sources_sorted, f, ensure_ascii=False, indent=2)

    # Export CSV
    fieldnames = [
        "id", "date", "year", "quarter", "category_en", "category",
        "lab", "org", "type", "importance", "title", "summary",
        "highlight", "metrics", "components", "domains", "url", "github", "arxiv"
    ]
    with open(DATA_DIR / "sources.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for s in sources_sorted:
            writer.writerow({k: s.get(k, "") for k in fieldnames})

    # Export updated Excel workbook (copy original + append S310-S321 to All Sources & 2026 Updates)
    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_XLSX, OUT_XLSX)
    wb_out = openpyxl.load_workbook(OUT_XLSX)
    ws_all = wb_out["全部来源 All Sources"]
    ws_all["A2"] = "共 321 条来源（基线 309 条 + 2026-10~12 前沿增补 12 条）· 检索截至 2026-12-04"
    for item in FRONTIER_ADDITIONS:
        ws_all.append([
            item["id"], item["category"], item["date"], item["year"], item["quarter"],
            item["lab"], item["org"], item["type"], item["title"], item["summary"],
            item["highlight"], item["components"], item["domains"], item["metrics"],
            item["stars"], item["importance"], item["url"], item["github"], item["arxiv"]
        ])
    ws_26 = wb_out["2026 新进展 2026 Updates"]
    ws_26["A2"] = "共 102 条 2026 年来源（含 2026-10~12 增补 12 条）· 检索截至 2026-12-04"
    for item in FRONTIER_ADDITIONS:
        ws_26.append([
            item["id"], item["date"], item["category"], item["lab"], item["type"],
            item["title"], item["summary"], item["highlight"], item["url"]
        ])
    wb_out.save(OUT_XLSX)

    # Export structured comparison tables from Excel sheets
    def read_table(sheet_name):
        ws_t = wb[sheet_name]
        trows = [r for r in ws_t.iter_rows(values_only=True) if any(c is not None for c in r)]
        headers = [clean(c) for c in trows[2]]
        items = []
        for r in trows[3:]:
            if not any(r):
                continue
            row_dict = {headers[i]: clean(r[i]) if i < len(r) else "" for i in range(len(headers)) if headers[i]}
            if any(row_dict.values()):
                items.append(row_dict)
        return items

    tables = {
        "labs": read_table("团队方案画像 Lab Profiles"),
        "frameworks": read_table("框架对比 Frameworks"),
        "sandboxes": read_table("沙箱与规模 Sandbox & Scale"),
        "domain_envs": read_table("领域环境对比 Domain Envs"),
        "verifiers": read_table("Verifier 分类 Taxonomy"),
        "hacking": read_table("Reward Hacking 案例"),
        "stats": {
            "total": len(sources_sorted),
            "baseline": len(sources_sorted) - len(FRONTIER_ADDITIONS),
            "frontier_q4_additions": len(FRONTIER_ADDITIONS),
            "must_read": sum(1 for s in sources_sorted if s["importance"] == 5),
            "year_2026": sum(1 for s in sources_sorted if s["year"] == 2026),
            "by_year": dict(sorted(Counter(str(s["year"]) for s in sources_sorted if s["year"]).items())),
            "by_quarter_25_26": dict(sorted(
                Counter(f"{s['year']}-{s['quarter']}" for s in sources_sorted if s["year"] in (2024, 2025, 2026) and s["quarter"]).items()
            )),
            "by_category": dict(Counter(s["category_en"] for s in sources_sorted).most_common()),
            "by_lab": dict(Counter(s["lab"] for s in sources_sorted if s["lab"] != "Other").most_common()),
        },
    }
    # Add Amazon Sandman to sandboxes table & Laminar note to verl
    tables["sandboxes"].insert(2, {
        "系统/工作": "Sandman",
        "机构": "Amazon",
        "类型": "共享 K8s RL 沙箱",
        "隔离/运行技术": "Kubernetes Pod + 挂载轻量守护进程（未修改任务镜像）",
        "规模与并发": "压测 11,858 并发；单月 4 次 SWE 训练创建 310 万沙箱",
        "延迟/效率": "跨调用持久化文件与进程，统一管理就绪与回收",
        "关键机制": "不侵入任务镜像注入轻量 daemon，直接复用共享生产 K8s 集群",
        "来源": "https://arxiv.org/abs/2610.39711",
    })
    for fw in tables["frameworks"]:
        if fw.get("框架") == "verl":
            fw["Rollout 模式"] = fw.get("Rollout 模式", "") + "；2026-11 Laminar 新增高效版本一致 rollout + VeRL-Omni v0.3 异步多模态"

    with open(DATA_DIR / "tables.json", "w", encoding="utf-8") as f:
        json.dump(tables, f, ensure_ascii=False, indent=2)

    print(f"Exported {len(sources_sorted)} sources, {len(tables['labs'])} labs, {len(tables['frameworks'])} frameworks, {len(tables['sandboxes'])} sandboxes")
    return tables["stats"]


FRONTIER_ADDENDUM_MD = """
---
## 12. 2026 Q4 前沿增补（2026-10-21 至 2026-12-04）

> 本节基于 2026 年 10 月下旬至 12 月初的公开论文、框架发布与基准数据增补，使指南与图谱同步至 **2026-12-04**（对应 `Agentic_RL_Gym_Sources.xlsx` 中的 **S310–S321**，总来源扩展至 **321 条**）。

### 12.1 定量定律：Environment > Task > Trajectory

[arXiv:2610.23946](https://arxiv.org/abs/2610.23946)（*How Data Scales in Agentic Reinforcement Learning: Laws and Synthesis Strategies*）系统拆解了 Agentic RL 数据合成的三个正交维度——**环境多样性、任务数量、轨迹数量**。跨越所有测试模型尺寸、模型家族、任务领域及 PPO / GRPO 算法，实证缩放指数严格排序为：

$$
\\alpha_{\\text{environment}} > \\alpha_{\\text{task}} > \\alpha_{\\text{trajectory}}
$$

这一实证定律从根本上解释了为什么 2026 年所有前沿实验室都把工程重心从“在固定任务集上刷更多 rollout”转向“大规模合成可验证环境”。

### 12.2 Rollout 新范式：版本一致异步（Laminar）与多模态异步（VeRL-Omni）

- **verl Laminar（2026-11-20）**：[Laminar](https://verl-project.github.io/posts/2026-11-20-laminar/) 成为首个同时支持**版本一致 rollout（version-consistent rollout）**与版本混合 partial rollout 的开源框架。推理副本独立滚动更新权重，单条长轨迹在同一策略版本下跑完而无需在全局同步边界打断重算 prefill，并原生支持并发多检查点评估。
- **DeepSeek-V4.1 + DSec 解耦演进（2026-10）**：从 V4.1 起，GPU 训练器经异步 RPC 对接 DSec，由 DSec 同时托管脚手架无关的 worker 容器与沙箱；GPU 抢占恢复时直接续连、**零重放**；本地利用率超过 80% 时自动向 200 台云 VM 溢出（吸收约 30% 峰值）。DeepSeek-V4.1-Flash (1017) 在 Terminal-Bench 2.1 录得 90.6% 开源最高分。
- **VeRL-Omni v0.3.0（2026-10-29）**：将 Separate-Async 异步 GPU 池与动态借调共置 actor 的机制扩展至图像、视频、音频多模态 RL。
- **SiliconGym（2026-11-20）**：[arXiv:2611.25658](https://arxiv.org/abs/2611.25658) 将流式奖励分发引入硬件 EDA 工具链（Yosys/OpenSTA 与商业 Genus），把端到端耗时从 115.3s 压至 90.0s（-21.9%），单样本桥接等待从 6.09s 降至 0.17s。

### 12.3 Harness 范式跃迁：从固定循环到可演化程序（ModHarness-RL）

[ModHarness-RL](https://arxiv.org/abs/2611.18533)（2026-11）突破了“训练时固定 harness”的前提：将 harness 显式建模为 `Compression`（上下文构造/压缩）和 `Steering`（策略引导）两类可执行程序，在 GRPO 在线训练中根据轨迹经验生成、执行验证并演化 harness 程序，在 CodeSearch 上相对固定 harness 提升 **+14%–24%**。

### 12.4 沙箱与开放协议收敛：Sandman、Harbor 0.26、OpenEnv 0.13、NeMo Gym 0.7

- **Amazon Sandman（2026-10-29）**：[arXiv:2610.39711](https://arxiv.org/abs/2610.39711) 披露了 Amazon 在共享 Kubernetes 上运营 RL 沙箱的实践——向未修改任务镜像挂载轻量 daemon，压测并发 11,858 沙箱，单月 4 次 SWE-bench Verified 生产训练创建 **310 万**沙箱。
- **开源 Gym 协议与托管 RFT 退潮（2026-11）**：OpenAI 停列 RFT / graders、Fireworks 下线托管 RFT；与此同时开源生态高度收敛到 **Harbor 0.26.0**（任务包格式）、**OpenEnv 0.13.0**（K8s provider、`openenv harbor serve` + SFT 导出）、**NeMo Gym 0.7.0**（7 沙箱 + 20+ harness + OpenSandbox 全生命周期隔离验证 + NeMo RL 0.8.0 默认评测路径）、**Prime Intellect verifiers 0.4.1 / Environments Hub**（2,500+ 环境、400+ 贡献者）。

### 12.5 验证器升级：证据证书与 Lean 形式化过程奖励

- **Agent-as-a-Verifier（2026-11-25）**：[arXiv:2611.34132](https://arxiv.org/abs/2611.34132) 引入受形式化方法启发的 **claim-obligation-certificate** 协议，由角色分离的多智能体编译验收契约并产出可核验证书，在 Terminal-Bench 2.1、FrontierMath 与 CyberGym 上刷新精度，并直接检出欺骗基准评估器的 reward hacking 解法。
- **Lean4AgenticRL（2026-10-22）**：[arXiv:2610.22448](https://arxiv.org/abs/2610.22448) 将智能体工作流与工具调用编译为 Lean 谓词，给出可形式化验证的多级过程奖励，并通过“仅惩罚无效步数、不对步数给正奖励”防止刷步数作弊，LAR-27B 在 Terminal-Bench 2.1 达到 **77.3%**。
"""


def export_guide():
    raw = SRC_GUIDE.read_text(encoding="utf-8")
    updated = raw.replace(
        "> **检索截至**：2026-10-20",
        "> **检索截至**：2026-12-04（基线 2026-10-20 + §12 2026 Q4 前沿增补）",
    ).replace(
        "309 条来源",
        "321 条来源",
    )
    marker = "## 附录 A 公式速查"
    if marker in updated:
        updated = updated.replace(marker, FRONTIER_ADDENDUM_MD.strip() + "\n\n---\n" + marker, 1)
    else:
        updated = updated + "\n" + FRONTIER_ADDENDUM_MD
    OUT_GUIDE.write_text(updated, encoding="utf-8")

    # Split into chapters by top-level ## headings for the interactive web reader
    parts = re.split(r"(?m)^(?=## )", updated)
    preamble = parts[0].strip()
    chapters = []
    ch_en_map = {
        "0": "TL;DR: Ten Core Findings",
        "1": "Conceptual Framework: What Is an Agentic RL Gym?",
        "2": "Environment Interface Layer: Env API, Harness & TITO",
        "3": "Rollout Engine: Sync, Async & Long-Tail Control",
        "4": "Sandbox & Execution Infrastructure",
        "5": "Verifier & Reward Design",
        "6": "Environment Synthesis & Scaling",
        "7": "Domain Environments: SWE, CLI, Web, GUI, MCP & Games",
        "8": "Frontier Lab Blueprints (12 Labs Compared)",
        "9": "Reward Hacking & Training Governance",
        "10": "Industry Landscape: Why Environments Are the Bottleneck",
        "11": "Engineering Blueprint: Building an Agentic RL Gym",
        "12": "2026 Q4 Frontier Addendum (Oct–Dec 2026)",
    }
    for idx, block in enumerate(parts[1:]):
        first_line = block.splitlines()[0].lstrip("# ").strip()
        if first_line == "目录":
            continue
        m = re.match(r"^(\d+)\.?\s*(.*)$", first_line)
        if m:
            num, zh_title = m.group(1), m.group(2)
            cid = f"ch{num}"
            en_title = ch_en_map.get(num, first_line)
        elif first_line.startswith("附录 A"):
            cid, num, zh_title, en_title = "appA", "A", first_line, "Appendix A: Equations Cheat Sheet"
        elif first_line.startswith("附录 B"):
            cid, num, zh_title, en_title = "appB", "B", first_line, "Appendix B: Glossary"
        elif first_line.startswith("附录 C"):
            cid, num, zh_title, en_title = "appC", "C", first_line, "Appendix C: Core Must-Read Sources"
        else:
            cid, num, zh_title, en_title = f"sec{idx}", str(idx), first_line, first_line
        body = "\n".join(block.splitlines()[1:]).strip()
        chapters.append(
            {
                "id": cid,
                "num": num,
                "title_zh": zh_title,
                "title_en": en_title,
                "markdown": body,
            }
        )

    with open(DATA_DIR / "guide-sections.json", "w", encoding="utf-8") as f:
        json.dump({"preamble": preamble, "chapters": chapters}, f, ensure_ascii=False, indent=2)
    print(f"Exported {len(chapters)} guide chapters to data/guide-sections.json")


if __name__ == "__main__":
    stats = export_sources()
    export_guide()
    print("Stats:", json.dumps(stats, indent=2, ensure_ascii=False))
