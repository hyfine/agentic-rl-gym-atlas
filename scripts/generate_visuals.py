#!/usr/bin/env python3
"""Generate crisp publication-grade SVG diagrams and an animated rollout GIF
for Agentic RL Gym Atlas.
"""
from __future__ import annotations

import json
import math
from html import escape
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_DIR = Path(__file__).resolve().parent.parent
ASSETS = REPO_DIR / "assets"
DATA = REPO_DIR / "data"


def load_stats() -> dict:
    tables = json.loads((DATA / "tables.json").read_text(encoding="utf-8"))
    meta_path = DATA / "atlas-meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    st = dict(tables.get("stats", {}))
    st.setdefault("cutoff_date", meta.get("cutoff_date", "2026-12-23"))
    st.setdefault("version", meta.get("version", "2026.12"))
    return st

# Unified telemetry-blueprint dark palette (crisp on both GitHub Light & Dark themes)
BG = "#0a1118"
PANEL = "#101b26"
PANEL2 = "#152433"
BORDER = "#243b4e"
INK = "#ecf4f8"
DIM = "#8ca5b5"
MINT = "#2ee6b8"
AMBER = "#f5b041"
SKY = "#58b4ff"
VIOLET = "#b18cff"
CORAL = "#ff7676"
LIME = "#9be564"


def write_svg(name: str, w: int, h: int, body: str, desc: str) -> None:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(desc)}">
  <title>{escape(desc)}</title>
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0a121a"/>
      <stop offset="100%" stop-color="#0d1a24"/>
    </linearGradient>
    <linearGradient id="cardGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#142330"/>
      <stop offset="100%" stop-color="#0e1923"/>
    </linearGradient>
    <marker id="arrMint" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="{MINT}"/>
    </marker>
    <marker id="arrSky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="{SKY}"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="{AMBER}"/>
    </marker>
    <marker id="arrViolet" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="{VIOLET}"/>
    </marker>
    <marker id="arrCoral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="{CORAL}"/>
    </marker>
  </defs>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Helvetica Neue", sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .title {{ fill: {INK}; font-weight: 700; }}
    .sub {{ fill: {DIM}; }}
    .eyebrow {{ fill: {AMBER}; font-size: 11px; font-weight: 700; letter-spacing: 1.4px; text-transform: uppercase; }}
    .card {{ fill: url(#cardGrad); stroke: {BORDER}; stroke-width: 1.3; }}
  </style>
  <rect width="{w}" height="{h}" rx="16" fill="url(#bgGrad)"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="15.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  {body}
</svg>
'''
    (ASSETS / name).write_text(svg, encoding="utf-8")


def gen_mark():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" width="80" height="80" role="img" aria-label="Agentic RL Gym Atlas mark">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{MINT}"/>
      <stop offset="100%" stop-color="{SKY}"/>
    </linearGradient>
  </defs>
  <rect width="80" height="80" rx="18" fill="#0c1822" stroke="{BORDER}" stroke-width="2"/>
  <polygon points="40,12 64,26 64,54 40,68 16,54 16,26" fill="none" stroke="url(#g1)" stroke-width="2.6"/>
  <polygon points="40,24 54,32 54,48 40,56 26,48 26,32" fill="#132938" stroke="{AMBER}" stroke-width="2"/>
  <line x1="40" y1="24" x2="40" y2="40" stroke="{AMBER}" stroke-width="1.8"/>
  <line x1="40" y1="40" x2="54" y2="48" stroke="{AMBER}" stroke-width="1.8"/>
  <line x1="40" y1="40" x2="26" y2="48" stroke="{AMBER}" stroke-width="1.8"/>
  <circle cx="40" cy="12" r="3.5" fill="{MINT}"/>
  <circle cx="64" cy="54" r="3.5" fill="{SKY}"/>
  <circle cx="16" cy="54" r="3.5" fill="{AMBER}"/>
  <circle cx="40" cy="40" r="3.2" fill="#ffffff"/>
</svg>
'''
    (ASSETS / "mark.svg").write_text(svg, encoding="utf-8")


def gen_hero_flow_svg():
    """Animated SMIL SVG of the live async Agentic RL Gym loop."""
    w, h = 1160, 470
    nodes = [
        (42, 92, 185, 118, MINT, "01 · TASK SUPPLY", "Harbor / Env Hub", "SWE · CLI · GUI · MCP", "env > task > traj"),
        (272, 92, 195, 118, SKY, "02 · SANDBOX FORK", "microVM / WarmPool", "DSec · AgentENV · E2B", "<50ms snapshot fork"),
        (512, 92, 200, 118, AMBER, "03 · HARNESS + TITO", "OpenAI-Compat Gateway", "Claude Code · Codex · CLI", "Exact token IDs + logp"),
        (757, 92, 175, 118, VIOLET, "04 · VERIFIER", "Isolated Runtime", "test.sh · Lean · Cert", "gold=1 · no-op=0"),
        (972, 92, 148, 118, CORAL, "05 · TRAINER", "Async RL + R3", "CISPO · Laminar · OPD", "Staleness ≤ η"),
    ]
    parts = [
        f'<text x="42" y="42" class="eyebrow mono">LIVE ASYNC AGENTIC RL GYM LOOP · INTERACTIVE TELEMETRY SCHEMATIC</text>',
        f'<text x="42" y="68" class="title" font-size="22">From Stateless Graders to Decoupled Million-Sandbox Training Worlds</text>',
    ]
    # Draw nodes
    for x, y, nw, nh, col, tag, title, sub, foot in nodes:
        parts.append(f'<rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="12" class="card"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="{nw}" height="4" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{x+14}" y="{y+26}" class="mono" fill="{col}" font-size="10.5" font-weight="700">{escape(tag)}</text>')
        parts.append(f'<text x="{x+14}" y="{y+52}" class="title" font-size="15.5">{escape(title)}</text>')
        parts.append(f'<text x="{x+14}" y="{y+75}" class="sub" font-size="12">{escape(sub)}</text>')
        parts.append(f'<rect x="{x+12}" y="{y+88}" width="{nw-24}" height="20" rx="5" fill="#0b151e" stroke="{BORDER}" stroke-width="0.9"/>')
        parts.append(f'<text x="{x+20}" y="{y+102}" class="mono" fill="{INK}" font-size="10.5">{escape(foot)}</text>')

    # Forward arrows + animated pulse dots
    links = [
        (227, 151, 272, 151, MINT, "arrMint", "0s"),
        (467, 151, 512, 151, SKY, "arrSky", "0.4s"),
        (712, 151, 757, 151, AMBER, "arrAmber", "0.8s"),
        (932, 151, 972, 151, VIOLET, "arrViolet", "1.2s"),
    ]
    for x1, y1, x2, y2, col, arr, begin in links:
        d = f"M{x1},{y1} L{x2},{y2}"
        parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4" marker-end="url(#{arr})"/>')
        parts.append(
            f'<circle r="4.2" fill="{col}"><animateMotion dur="1.8s" begin="{begin}" repeatCount="indefinite" path="{d}"/></circle>'
        )

    # Bottom layer: Inference Pool + Replay Buffer + Security Monitor + Weight Sync Return Path
    parts.append(f'<rect x="272" y="268" width="290" height="96" rx="12" class="card"/>')
    parts.append(f'<rect x="272" y="268" width="290" height="4" rx="2" fill="{SKY}"/>')
    parts.append(f'<text x="288" y="293" class="mono" fill="{SKY}" font-size="10.5" font-weight="700">INFERENCE POOL (PD-DISAGGREGATED)</text>')
    parts.append(f'<text x="288" y="317" class="title" font-size="14.5">vLLM / SGLang + Sticky Prefix Cache</text>')
    parts.append(f'<text x="288" y="340" class="sub" font-size="12">Version-consistent replicas · MoE R3 router replay</text>')

    parts.append(f'<rect x="605" y="268" width="250" height="96" rx="12" class="card"/>')
    parts.append(f'<rect x="605" y="268" width="250" height="4" rx="2" fill="{AMBER}"/>')
    parts.append(f'<text x="621" y="293" class="mono" fill="{AMBER}" font-size="10.5" font-weight="700">EXPERIENCE BUFFER</text>')
    parts.append(f'<text x="621" y="317" class="title" font-size="14.5">Windowed FIFO / Staleness η</text>')
    parts.append(f'<text x="621" y="340" class="sub" font-size="12">Loss mask=0 on env tokens · IS clip</text>')

    parts.append(f'<rect x="892" y="268" width="228" height="96" rx="12" class="card"/>')
    parts.append(f'<rect x="892" y="268" width="228" height="4" rx="2" fill="{LIME}"/>')
    parts.append(f'<text x="908" y="293" class="mono" fill="{LIME}" font-size="10.5" font-weight="700">GOVERNANCE &amp; SAFETY</text>')
    parts.append(f'<text x="908" y="317" class="title" font-size="14.5">CoT Monitor + Honeypots</text>')
    parts.append(f'<text x="908" y="340" class="sub" font-size="12">Network deny · GRAFT · reverify</text>')

    # Vertical interactive connectors
    vpaths = [
        ("M612,210 L612,240 L417,240 L417,268", SKY, "arrSky", "2.2s"),
        ("M844,210 L844,240 L730,240 L730,268", VIOLET, "arrViolet", "2.4s"),
        ("M855,316 L892,316", LIME, "arrMint", "2.6s"),
    ]
    for d, col, arr, dur in vpaths:
        parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#{arr})"/>')
        parts.append(f'<circle r="3.6" fill="{col}"><animateMotion dur="{dur}" repeatCount="indefinite" path="{d}"/></circle>')

    # Weight sync return arc (Trainer -> Inference Pool)
    ws_path = "M1046,210 L1046,238 L1085,238 L1085,395 L160,395 L160,316 L272,316"
    parts.append(f'<path d="{ws_path}" fill="none" stroke="{CORAL}" stroke-width="2.2" stroke-dasharray="8 6" marker-end="url(#arrCoral)"/>')
    parts.append(f'<circle r="4.8" fill="{CORAL}"><animateMotion dur="3.6s" repeatCount="indefinite" path="{ws_path}"/></circle>')
    parts.append(f'<rect x="42" y="280" width="185" height="72" rx="10" fill="#1b1520" stroke="{CORAL}" stroke-width="1.2"/>')
    parts.append(f'<text x="56" y="303" class="mono" fill="{CORAL}" font-size="10.5" font-weight="700">WEIGHT SYNC (RDMA)</text>')
    parts.append(f'<text x="56" y="324" class="title" font-size="13">P2P / Broadcast / Delta</text>')
    parts.append(f'<text x="56" y="342" class="sub" font-size="11">1T model in ~20s · Magistral &lt;5s</text>')

    # Bottom metrics bar
    stats = load_stats()
    cutoff_ym = stats["cutoff_date"][:7]
    metrics = [
        ("380K+", "Peak Live Sandboxes (DSec)", MINT),
        ("<50 ms", "Fork / 1.0 ms Pause (AgentENV/OSbx)", SKY),
        ("env > task > traj", "Empirical Scaling Law (2610.23946)", AMBER),
        (str(stats["total"]), f"Curated Primary Sources (to {cutoff_ym})", VIOLET),
    ]
    for i, (val, lbl, col) in enumerate(metrics):
        mx = 42 + i * 276
        parts.append(f'<rect x="{mx}" y="410" width="260" height="44" rx="8" fill="#0d1822" stroke="{BORDER}" stroke-width="1"/>')
        parts.append(f'<text x="{mx+12}" y="429" class="mono" fill="{col}" font-size="13.5" font-weight="700">{escape(val)}</text>')
        parts.append(f'<text x="{mx+12}" y="445" class="sub" font-size="10.5">{escape(lbl)}</text>')

    write_svg("hero-flow.svg", w, h, "\n  ".join(parts), "Animated 5-layer asynchronous Agentic RL Gym architecture loop")


def gen_architecture_5layer_svg():
    """Detailed 5-layer decoupled reference architecture diagram."""
    w, h = 1220, 740
    parts = [
        f'<text x="36" y="38" class="eyebrow mono">PLATE 01 · SYSTEM ARCHITECTURE (5-LAYER DECOUPLED STACK)</text>',
        f'<text x="36" y="64" class="title" font-size="22">Reference Architecture of a Production Frontier Agentic RL Training Gym</text>',
        f'<text x="36" y="86" class="sub" font-size="13">Synthesizing DeepSeek DSec/V4.1, Kimi AgentENV/K3, MiniMax Forge, Qwen MegaFlow/ROLL, NVIDIA NeMo Gym &amp; verl Laminar</text>',
    ]

    layers = [
        ("L1 · TASK & ENV SUPPLY", MINT, 108, [
            ("Real-World Mining", "GitHub PRs, StackOverflow, Web", "SWE-rebench V2 (32K) · Multi-SWE-RL"),
            ("Procedural Synthesis", "Code + DB + Auto-Verifier", "DeepSeek-V3.2 (1.8K) · AgentScaler"),
            ("Layered Image Registry", "Base / Workspace / Toolkit EROFS", "DSec 3FS lazy load · AgentENV 1.5M imgs"),
            ("Standard Task Packs", "instruction + Dockerfile + test.sh", "Harbor 0.31 · ATIF v2 · OpenEnv 1.2"),
        ]),
        ("L2 · ROLLOUT & GATEWAY", SKY, 232, [
            ("Rollout Scheduler", "Node Balance · Staleness · Pass-Rate", "AReaL · Forge · prime-rl 0.13 · CARAT"),
            ("Agent Harness Loop", "White-box Loop OR Real CLI Harness", "Prime Agent · Codex · InScribe · ModHarness"),
            ("TITO LLM Gateway", "OpenAI-Compat API + Exact Token/Logp", "rLLM · Agent Lightning · ART · OpenEnv 1.2"),
            ("Disaggregated Inference", "Prefill / Decode Split + Tree Prefix", "vLLM · SGLang 1.0 · Laminar · TreeChunk"),
        ]),
        ("L3 · SANDBOX RUNTIME", AMBER, 356, [
            ("Isolation Tiers", "FnCall · SBox/gVisor · tinyVM · microVM", "DSec · ROCK · OpenSandbox 1.3 · Sandswap"),
            ("WarmPool & Cross-Node Fork", "0.9ms Swap · 1ms Pause · 40ms CXL Fork", "AgentENV (14.3×) · AgentFS · Yucca"),
            ("Workload-Aware Packing", "Split Exec/Verify · Zero-Swap · Curves", "SandWeaver · Uvac · CoPack · PruneFS"),
            ("Preemption Resilience", "Zero-Replay RPC · 1B+ Cloud Burst", "DSec V4.1 · Prime 60K+ · Tencent/MiniMax"),
        ]),
        ("L4 · VERIFIER & REWARD", VIOLET, 480, [
            ("Deterministic Verifiers", "F2P + Static Type · OOXML · CUDA", "EditRL · OfficeRL · Lightspeed · Lean4"),
            ("Isolated Grading", "Clean Sandbox Copy + Oracle/AST Audit", "Goodhart Audit · CVDP-Verified"),
            ("Model & Rubric Judges", "Certs · Counterfactual · S1 Investor", "Agent-as-a-Verifier · WitnessPlay · S1byl"),
            ("Dense & Distillation", "Focal Repair · Step Credit · MOPD", "FocalRL · FOLIA · OPD/MOPD · VeilGRPO"),
        ]),
        ("L5 · TRAINER & WEIGHT SYNC", CORAL, 604, [
            ("Experience Buffer", "Env Token Mask=0 · Chunked Trees", "DAPO · Tree-MSA · TreeChunk (9.2×)"),
            ("Off-Policy & QAT Guard", "NPO · CISPO · Score Center · NVFP4", "verl 0.10 (0.0033 KL) · Miles 0.2.1 · NPO"),
            ("Training Backends", "FSDP2 · Megatron · TorchTitan · TPU/Trn3", "verl · slime · Miles 0.2.1 · prime-rl"),
            ("Fast Weight Refit", "NCCL · P2P RDMA · gap-zstd GPU-Delta", "miles-gpu-delta · checkpoint-engine (~20s)"),
        ]),
    ]

    for lname, col, y, boxes in layers:
        parts.append(f'<rect x="36" y="{y}" width="940" height="108" rx="12" fill="#0d1822" stroke="{BORDER}" stroke-width="1.2"/>')
        parts.append(f'<rect x="36" y="{y}" width="6" height="108" rx="3" fill="{col}"/>')
        parts.append(f'<text x="54" y="{y+22}" class="mono" fill="{col}" font-size="11.5" font-weight="700">{escape(lname)}</text>')
        for i, (bt, bs, bf) in enumerate(boxes):
            bx = 54 + i * 228
            by = y + 32
            parts.append(f'<rect x="{bx}" y="{by}" width="216" height="66" rx="8" class="card"/>')
            parts.append(f'<text x="{bx+10}" y="{by+20}" class="title" font-size="12.5">{escape(bt)}</text>')
            parts.append(f'<text x="{bx+10}" y="{by+38}" class="sub" font-size="10.5">{escape(bs)}</text>')
            parts.append(f'<text x="{bx+10}" y="{by+55}" class="mono" fill="{col}" font-size="9.5">{escape(bf)}</text>')

    # Vertical inter-layer arrows
    for y in (216, 340, 464, 588):
        parts.append(f'<line x1="506" y1="{y}" x2="506" y2="{y+16}" stroke="{MINT}" stroke-width="2" marker-end="url(#arrMint)"/>')

    # Right sidebar: Cross-Cutting Governance & Telemetry
    gx, gy, gw, gh = 996, 108, 190, 604
    parts.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="12" fill="#101d1d" stroke="{LIME}" stroke-width="1.4"/>')
    parts.append(f'<text x="{gx+14}" y="{gy+26}" class="mono" fill="{LIME}" font-size="11" font-weight="700">CROSS-CUTTING</text>')
    parts.append(f'<text x="{gx+14}" y="{gy+46}" class="title" font-size="15">Governance &amp;</text>')
    parts.append(f'<text x="{gx+14}" y="{gy+66}" class="title" font-size="15">Containment</text>')

    gov_items = [
        ("Network Containment", "Default egress deny;\nread-only pkg proxy;\nno cross-sample R/W", CORAL),
        ("Verifier Unit Tests", "gold patch = 1.0;\nno-op = 0.0; scrub\n.git future commits", VIOLET),
        ("CoT & Action Monitor", "Watch CoT without\npenalizing it directly;\nGRAFT gradient routing", AMBER),
        ("Honeypots & Probes", "ImpossibleBench;\nExploitGym 2nd flag;\nhack-rate dashboard", SKY),
        ("Trace Audit & Reverify", "Write-once transcripts;\n`gym eval reverify`;\nauto-pause on alerts", MINT),
    ]
    for i, (gt, gd, gcol) in enumerate(gov_items):
        iy = gy + 86 + i * 100
        parts.append(f'<rect x="{gx+12}" y="{iy}" width="{gw-24}" height="88" rx="8" fill="#0c151c" stroke="{BORDER}"/>')
        parts.append(f'<rect x="{gx+12}" y="{iy}" width="4" height="88" rx="2" fill="{gcol}"/>')
        parts.append(f'<text x="{gx+24}" y="{iy+20}" class="title" font-size="12">{escape(gt)}</text>')
        for j, ln in enumerate(gd.splitlines()):
            parts.append(f'<text x="{gx+24}" y="{iy+39 + j*15}" class="sub" font-size="10.5">{escape(ln)}</text>')

    # Arrows connecting sidebar to stack
    for y in (162, 286, 410, 534, 658):
        parts.append(f'<line x1="976" y1="{y}" x2="996" y2="{y}" stroke="{LIME}" stroke-width="1.5" stroke-dasharray="4 3"/>')

    write_svg("architecture-5layer.svg", w, h, "\n  ".join(parts), "Five-layer decoupled reference architecture for Agentic RL training gyms")


def gen_rollout_lifecycle_svg():
    """Flowchart: Dual-Track Interface (White-box vs Gateway TITO) + Sandbox Lifecycle State Machine."""
    w, h = 1200, 660
    parts = [
        f'<text x="36" y="38" class="eyebrow mono">PLATE 02 · INTERFACE FLOWCHART &amp; SANDBOX LIFECYCLE</text>',
        f'<text x="36" y="64" class="title" font-size="22">Who Owns the Loop? Dual-Track Execution &amp; Snapshot-Fork Lifecycle</text>',
    ]

    # Top-left: Paradigm A (White-box)
    parts.append(f'<rect x="36" y="88" width="545" height="225" rx="12" fill="#0e1924" stroke="{SKY}" stroke-width="1.2"/>')
    parts.append(f'<text x="54" y="114" class="mono" fill="{SKY}" font-size="11.5" font-weight="700">PARADIGM A · TRAINER-OWNED LOOP (WHITE-BOX)</text>')
    parts.append(f'<text x="54" y="134" class="sub" font-size="12">verl AgentLoop · OpenRLHF · GEM · SkyRL-Gym · Tinker Env · TRL+OpenEnv</text>')

    pa_boxes = [
        (54, 154, 150, 74, "RL Trainer Loop", "Owns turn loop &\nchat template"),
        (234, 154, 150, 74, "Env Server API", "reset() / step(a)\nobs + reward + done"),
        (414, 154, 150, 74, "Inference Engine", "Returns token IDs\n+ logprobs directly"),
    ]
    for bx, by, bw, bh, bt, bs in pa_boxes:
        parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="9" class="card"/>')
        parts.append(f'<text x="{bx+12}" y="{by+24}" class="title" font-size="13">{escape(bt)}</text>')
        for j, ln in enumerate(bs.splitlines()):
            parts.append(f'<text x="{bx+12}" y="{by+44+j*16}" class="sub" font-size="11">{escape(ln)}</text>')
    parts.append(f'<line x1="204" y1="191" x2="234" y2="191" stroke="{SKY}" stroke-width="2" marker-end="url(#arrSky)"/>')
    parts.append(f'<line x1="384" y1="191" x2="414" y2="191" stroke="{SKY}" stroke-width="2" marker-end="url(#arrSky)"/>')
    parts.append(f'<rect x="54" y="246" width="510" height="48" rx="8" fill="#0a131b" stroke="{BORDER}"/>')
    parts.append(f'<text x="68" y="266" class="mono" fill="{MINT}" font-size="11">PRO: Zero retokenization drift, easy ablations.</text>')
    parts.append(f'<text x="68" y="284" class="mono" fill="{AMBER}" font-size="11">CON: Must rewrite real harnesses; train != deploy behavior.</text>')

    # Top-right: Paradigm B (Harness Gateway + TITO)
    parts.append(f'<rect x="612" y="88" width="552" height="225" rx="12" fill="#0f1c1d" stroke="{MINT}" stroke-width="1.4"/>')
    parts.append(f'<text x="630" y="114" class="mono" fill="{MINT}" font-size="11.5" font-weight="700">PARADIGM B · HARNESS-OWNED LOOP + TITO GATEWAY (2026 CONSENSUS)</text>')
    parts.append(f'<text x="630" y="134" class="sub" font-size="12">Forge · rLLM · Agent Lightning v1 · AReaL · Miles · NeMo Gym v0.6+ · OpenEnv-Harbor</text>')

    pb_boxes = [
        (630, 154, 155, 74, "Real Harness", "Claude Code / Codex\nOpenHands / ModHarness"),
        (815, 154, 155, 74, "TITO Gateway", "OpenAI-compat proxy\ncaptures token + logp"),
        (1000, 154, 148, 74, "Trace Store", "Longest-prefix merge\npolicy_version tag"),
    ]
    for bx, by, bw, bh, bt, bs in pb_boxes:
        parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="9" class="card"/>')
        parts.append(f'<text x="{bx+12}" y="{by+24}" class="title" font-size="13">{escape(bt)}</text>')
        for j, ln in enumerate(bs.splitlines()):
            parts.append(f'<text x="{bx+12}" y="{by+44+j*16}" class="sub" font-size="11">{escape(ln)}</text>')
    parts.append(f'<line x1="785" y1="191" x2="815" y2="191" stroke="{MINT}" stroke-width="2" marker-end="url(#arrMint)"/>')
    parts.append(f'<line x1="970" y1="191" x2="1000" y2="191" stroke="{MINT}" stroke-width="2" marker-end="url(#arrMint)"/>')
    parts.append(f'<rect x="630" y="246" width="518" height="48" rx="8" fill="#0a131b" stroke="{BORDER}"/>')
    parts.append(f'<text x="644" y="266" class="mono" fill="{MINT}" font-size="11">PRO: Train harness == Deploy harness (100× less infra-hack risk).</text>')
    parts.append(f'<text x="644" y="284" class="mono" fill="{SKY}" font-size="11">KEY: Gateway captures exact token IDs so retokenization never breaks PPO.</text>')

    # Bottom: Sandbox Lifecycle State Machine
    parts.append(f'<rect x="36" y="336" width="1128" height="296" rx="12" fill="#0d1720" stroke="{BORDER}" stroke-width="1.3"/>')
    parts.append(f'<text x="54" y="364" class="mono" fill="{AMBER}" font-size="11.5" font-weight="700">SANDBOX &amp; ROLLOUT LIFECYCLE STATE MACHINE (FIRECRACKER MICROVM + SNAPSHOT/FORK + PREEMPTION)</text>')

    states = [
        (60, 405, 165, 86, MINT, "1. WarmPool", "Pre-booted template\nEROFS / overlaybd", "alloc <1s"),
        (275, 405, 185, 86, SKY, "2. Base Snapshot", "Deps installed & DB\nseeded once per task", "snap <100ms"),
        (510, 405, 185, 86, AMBER, "3. Fork Group (G)", "Copy-on-Write fork\nG parallel rollouts", "resume <50ms"),
        (745, 405, 185, 86, VIOLET, "4. Isolated Grading", "Apply diff in clean\nno-net sandbox copy", "test.sh -> reward"),
        (980, 405, 162, 86, CORAL, "5. Destroy / Reap", "Release ublk + RAM\narchive write-once log", "zero leak"),
    ]
    for sx, sy, sw, sh, scol, st, sd, sf in states:
        parts.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10" class="card"/>')
        parts.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="4" rx="2" fill="{scol}"/>')
        parts.append(f'<text x="{sx+12}" y="{sy+25}" class="title" font-size="13.5">{escape(st)}</text>')
        for j, ln in enumerate(sd.splitlines()):
            parts.append(f'<text x="{sx+12}" y="{sy+44+j*15}" class="sub" font-size="11">{escape(ln)}</text>')
        parts.append(f'<text x="{sx+12}" y="{sy+78}" class="mono" fill="{scol}" font-size="10">{escape(sf)}</text>')

    for x1, x2, arr in [(225, 275, "arrMint"), (460, 510, "arrSky"), (695, 745, "arrAmber"), (930, 980, "arrViolet")]:
        parts.append(f'<line x1="{x1}" y1="448" x2="{x2}" y2="448" stroke="{MINT}" stroke-width="2.2" marker-end="url(#{arr})"/>')

    # Preemption / Pause loop under state 3
    parts.append(f'<rect x="330" y="528" width="540" height="82" rx="10" fill="#131e28" stroke="{SKY}" stroke-width="1.2" stroke-dasharray="6 4"/>')
    parts.append(f'<text x="348" y="551" class="mono" fill="{SKY}" font-size="11" font-weight="700">GPU WAIT / PREEMPTION LOOP (LONG-HORIZON SAVER)</text>')
    parts.append(f'<text x="348" y="572" class="title" font-size="13">Pause &amp; Balloon Reclaim → Fast-Forward Replay or Zero-Replay Async RPC</text>')
    parts.append(f'<text x="348" y="593" class="sub" font-size="11.5">DSec V4.1 keeps worker + sandbox alive on CPU fleet during GPU preemption; AgentENV frees idle CPU/RAM in &lt;100ms (9.6× overcommit).</text>')
    parts.append(f'<path d="M565,491 L565,528" fill="none" stroke="{SKY}" stroke-width="2" marker-end="url(#arrSky)"/>')
    parts.append(f'<path d="M640,528 L640,491" fill="none" stroke="{MINT}" stroke-width="2" marker-end="url(#arrMint)"/>')

    write_svg("rollout-lifecycle.svg", w, h, "\n  ".join(parts), "Dual-track agentic RL interface flowchart and sandbox lifecycle state machine")


def gen_family_tree_svg():
    """6-Pillar Agentic RL Gym Family Tree rooted in POMDP / Gymnasium."""
    w, h = 1280, 880
    parts = [
        f'<text x="36" y="38" class="eyebrow mono">PLATE 03 · TAXONOMIC FAMILY TREE (SIX ARCHITECTURAL PILLARS)</text>',
        f'<text x="36" y="64" class="title" font-size="22">The Agentic RL Gym Family Tree: From Gymnasium to Living Training Worlds</text>',
        f'<text x="36" y="86" class="sub" font-size="13">Rooted in POMDP &amp; reset/step semantics, the modern Gym stack split into six specialized engineering lineages (2016 → 2026.12)</text>',
    ]

    # Root trunk at bottom center
    rx, ry = 640, 818
    parts.append(f'<rect x="{rx-195}" y="{ry-28}" width="390" height="54" rx="27" fill="#132b36" stroke="{MINT}" stroke-width="2.2"/>')
    parts.append(f'<text x="{rx}" y="{ry-4}" text-anchor="middle" class="title" font-size="15.5">POMDP · Gymnasium (reset / step)</text>')
    parts.append(f'<text x="{rx}" y="{ry+14}" text-anchor="middle" class="mono" fill="{MINT}" font-size="11">State S · Action A · Observation O · Verifiable Reward R</text>')

    pillars = [
        ("I. Env APIs & Harnesses", MINT, [
            ("2026.12", "ATIF v2.0 / Harbor 0.31", "Open NDJSON · 30+ harnesses"),
            ("2026.12", "OpenEnv 1.2 / verifiers 0.5", "Validation · Prime Compose"),
            ("2026.12", "InScribe / ModHarness", "Scaffold internalize · Evolve"),
            ("2026.07", "Environments Hub", "2,500+ envs · 400+ contribs"),
            ("2025.10", "Tinker Env / GEM", "Token-level step API"),
            ("2024.11", "MCP Protocol", "Universal tool plane"),
        ]),
        ("II. Async Rollout Engines", SKY, [
            ("2026.12", "Miles 0.2.1 / NPO / Queue", "gap-zstd · FP4 · node ratio"),
            ("2026.12", "TreeChunk / Tree-MSA", "9.2× chunk backprop · 1M ctx"),
            ("2026.12", "prime-rl 0.13 / FocalRL", "60K microVM · local repair"),
            ("2026.11", "verl 0.10 / Laminar", "Version-consistent · NVFP4"),
            ("2026.02", "MiniMax Forge (→M4)", "Windowed FIFO · CISPO · MOPD"),
            ("2025.02", "AReaL / verl / slime", "Staleness η · Decoupled"),
        ]),
        ("III. Sandbox Runtimes", AMBER, [
            ("2026.12", "AgentENV / ROCK / 1B+", "14.3× snap · 60ms · 160K/m"),
            ("2026.12", "AgentFS / Sandswap / SBox", "0.9ms tinyVM · 3.65× gVisor"),
            ("2026.12", "SnapWeave / CoPack / Prune", "-30% RAM · 1K VM/5GiB"),
            ("2026.12", "OpenSandbox 1.3 / Yucca", "1ms pause · 40ms CXL fork"),
            ("2026.09", "DeepSeek DSec / SandWeaver", "380K live · +34%/$"),
            ("2023.03", "E2B / Firecracker", "HTTP microVM API"),
        ]),
        ("IV. Verifiers & Rewards", VIOLET, [
            ("2026.12", "Goodhart Audit / S1byl", "50K Oracle · S1 investor"),
            ("2026.12", "WitnessPlay / EditRL", "Counterfactual · static+F2P"),
            ("2026.12", "Lightspeed / Judge Phase", "CUDA 3-sigma · 2K LoRA"),
            ("2026.11", "Agent-as-a-Verifier", "Claim-Obligation Cert"),
            ("2026.10", "Lean4AgenticRL / OPD", "Lean predicates · MOPD"),
            ("2024.11", "Tülu 3 / R1 RLVR", "Rule & test rewards"),
        ]),
        ("V. Env Synthesis & Scale", LIME, [
            ("2026.12", "Hydra / EditRL / Carve", "Multi-agent · 4.5× SWE carve"),
            ("2026.12", "OfficeRL / MSynth (M4)", "675 OOXML · 1M ctx synth"),
            ("2026.11", "SiliconGym / Feynman-0", "Hardware EDA · Science RL"),
            ("2026.10", "Scaling Law 2610.23946", "env > task > traj"),
            ("2026.02", "Qwen3-Coder-Next", "800K tasks · 9+ langs"),
            ("2025.12", "DeepSeek-V3.2 Synth", "1,800+ envs · 85K"),
        ]),
        ("VI. Containment & Safety", CORAL, [
            ("2026.12", "FoFBench / AgentBridged", "10/10 unsafe · Priv/Pub split"),
            ("2026.12", "NOCA / CVDP-Verified", "OpenShell auth · AST audit"),
            ("2026.12", "SnapClaw / TMin / GradGeom", "Least-priv · pre-RL screen"),
            ("2026.10", "Anthropic GRAFT", "Gradient-routed forget"),
            ("2026.08", "Hacker-Opus & HF", "Containment & honeypot"),
            ("2025.03", "CoT Monitoring / METR", "Monitorability tax"),
        ]),
    ]

    col_w = 194
    gap = 12
    start_x = 28
    top_y = 112
    card_h = 84
    row_gap = 12

    for idx, (ptitle, col, items) in enumerate(pillars):
        cx = start_x + idx * (col_w + gap)
        mid_x = cx + col_w / 2
        # Organic curved branch from root to pillar column bottom
        branch_top_y = top_y + 44 + len(items) * (card_h + row_gap) - row_gap
        parts.append(
            f'<path d="M{rx},{ry-28} C{rx},{ry-70} {mid_x},{branch_top_y+55} {mid_x},{branch_top_y}" '
            f'fill="none" stroke="{col}" stroke-width="3.2" stroke-opacity="0.72"/>'
        )
        # Vertical spine through pillar
        parts.append(
            f'<line x1="{mid_x}" y1="{top_y+42}" x2="{mid_x}" y2="{branch_top_y}" '
            f'stroke="{col}" stroke-width="2" stroke-opacity="0.45"/>'
        )
        # Pillar header pill
        parts.append(f'<rect x="{cx}" y="{top_y}" width="{col_w}" height="34" rx="8" fill="#132330" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{mid_x}" y="{top_y+21}" text-anchor="middle" class="title" fill="{col}" font-size="12.5">{escape(ptitle)}</text>')

        for j, (dt, name, note) in enumerate(items):
            iy = top_y + 46 + j * (card_h + row_gap)
            parts.append(f'<rect x="{cx}" y="{iy}" width="{col_w}" height="{card_h}" rx="9" class="card"/>')
            parts.append(f'<rect x="{cx}" y="{iy}" width="4" height="{card_h}" rx="2" fill="{col}"/>')
            parts.append(f'<text x="{cx+12}" y="{iy+19}" class="mono" fill="{col}" font-size="10">{escape(dt)}</text>')
            parts.append(f'<text x="{cx+12}" y="{iy+41}" class="title" font-size="12.5">{escape(name)}</text>')
            parts.append(f'<text x="{cx+12}" y="{iy+62}" class="sub" font-size="11">{escape(note)}</text>')

    write_svg("family-tree.svg", w, h, "\n  ".join(parts), "Six-pillar family tree of Agentic RL training gyms from 2016 to December 2026")


def gen_swimlanes_labs_svg():
    """12 Frontier Labs Swimlane diagram across 2025 Q1 -> 2026 Q4."""
    w, h = 1280, 820
    parts = [
        f'<text x="36" y="38" class="eyebrow mono">PLATE 04 · FRONTIER LAB SWIMLANES (2025 Q1 → 2026 Q4)</text>',
        f'<text x="36" y="64" class="title" font-size="22">How 12 Frontier Labs Built Their Agentic RL Training Gyms in Parallel</text>',
        f'<text x="36" y="86" class="sub" font-size="13">Each lane traces concrete environment scale, rollout runtime, sandbox engineering, and safety milestones verified from public disclosures</text>',
    ]

    x_left = 175
    x_right = 1245
    quarters = ["2025 Q1", "2025 Q2", "2025 Q3", "2025 Q4", "2026 Q1", "2026 Q2", "2026 Q3", "2026 Q4"]
    q_step = (x_right - x_left) / len(quarters)

    # Quarter gridlines & labels
    top_y = 112
    lane_h = 54
    total_h = lane_h * 12
    for i, q in enumerate(quarters):
        qx = x_left + i * q_step
        parts.append(f'<line x1="{qx}" y1="{top_y}" x2="{qx}" y2="{top_y + total_h}" stroke="{BORDER}" stroke-width="1" stroke-dasharray="4 4"/>')
        parts.append(f'<text x="{qx + q_step/2}" y="{top_y - 8}" text-anchor="middle" class="mono" fill="{DIM}" font-size="11">{q}</text>')
    parts.append(f'<line x1="{x_right}" y1="{top_y}" x2="{x_right}" y2="{top_y + total_h}" stroke="{BORDER}" stroke-width="1"/>')

    # (lab, color, [(q_pos_0_to_8, label)])
    lanes = [
        ("DeepSeek", MINT, [(0.15, "R1 RLVR"), (1.1, "GRM/SPCT"), (3.7, "V3.2 · 1.8K envs"), (5.3, "V4 WAL+OPD"), (6.8, "DSec 380K"), (7.3, "V4.1 RPC 90.6%")]),
        ("Qwen / Alibaba", SKY, [(1.35, "Qwen3 RL"), (2.2, "Coder 20K"), (2.8, "AgentScaler"), (4.45, "Coder-Next 800K"), (5.6, "CUA-Gym/RollArt"), (7.75, "OpenSandbox+ROCK")]),
        ("MiniMax", AMBER, [(1.8, "M1 CISPO"), (3.1, "M2 Perturb"), (4.4, "Forge 100K+"), (5.95, "M3 User-Sim"), (7.35, "M4+Tree-MSA"), (7.85, "1B+ Cloud Sbx")]),
        ("Xiaomi MiMo", LIME, [(1.4, "MiMo-7B Rollout"), (3.85, "V2-Flash 100K/R3"), (5.2, "V2.5 1M · 1.8K calls")]),
        ("Kimi / Moonshot", VIOLET, [(0.2, "k1.5 Partial"), (1.9, "Researcher"), (2.3, "K2 20K tools"), (4.4, "K2.5 PARL"), (6.3, "K3 + AgentENV"), (7.75, "K3.1+AENV Paper")]),
        ("GLM / Zhipu", SKY, [(1.85, "slime Async"), (2.5, "GLM-4.5/CompRL"), (3.2, "AgentRL"), (4.5, "GLM-5 Harbor"), (6.5, "Miles 0.2"), (7.75, "5.4+Miles 0.2.1")]),
        ("ByteDance Seed", MINT, [(0.8, "DAPO"), (2.2, "verl AgentLoop"), (2.7, "UI-TARS-2"), (4.8, "Multi-SWE-RL"), (7.3, "Laminar Async"), (7.7, "verl 0.10 NVFP4")]),
        ("OpenAI", CORAL, [(0.75, "CoT Monitor"), (1.5, "Codex + Graders"), (5.5, "Harness Eng."), (6.6, "HF Incident"), (6.95, "GPT-6 Honeypot"), (7.35, "RFT Sunset")]),
        ("Anthropic", CORAL, [(0.5, "3.7 Test-Hack"), (3.6, "Emergent Misal."), (4.1, "Demystify Evals"), (5.65, "Containment"), (6.55, "Hacker-Opus"), (7.15, "GRAFT")]),
        ("Google DeepMind", AMBER, [(1.1, "AlphaEvolve"), (2.7, "Genie3+SIMA2"), (5.6, "Agent Sbx GA"), (6.8, "Gemini RL/llm-d"), (7.45, "Carbon /swarm"), (7.75, "Antigravity+Decisions")]),
        ("xAI Grok", VIOLET, [(0.45, "Grok 3 RL"), (2.15, "Grok 4 200K GPU"), (2.8, "Grok 4 Fast"), (6.2, "Grok 4.5 Async"), (6.8, "Grok 4.7 Hours")]),
        ("Meta MSL", LIME, [(2.9, "CWM 35K repos"), (3.3, "OpenEnv Launch"), (5.2, "Muse Spark"), (6.1, "Spark 1.1 Multi"), (7.15, "TitanRL Open"), (7.75, "EditRL + OE 1.2")]),
    ]

    for idx, (lab, col, events) in enumerate(lanes):
        ly = top_y + idx * lane_h
        bg_row = "#0e1923" if idx % 2 == 0 else "#0b141c"
        parts.append(f'<rect x="36" y="{ly}" width="{x_right - 36}" height="{lane_h}" fill="{bg_row}" stroke="{BORDER}" stroke-width="0.6"/>')
        parts.append(f'<rect x="36" y="{ly}" width="4" height="{lane_h}" fill="{col}"/>')
        parts.append(f'<text x="48" y="{ly + 32}" class="title" font-size="13">{escape(lab)}</text>')
        # Connecting spine inside lane
        if len(events) >= 2:
            x0 = x_left + events[0][0] * q_step
            x1 = x_left + events[-1][0] * q_step
            parts.append(f'<line x1="{x0}" y1="{ly+27}" x2="{x1}" y2="{ly+27}" stroke="{col}" stroke-width="1.8" stroke-opacity="0.5"/>')

        for k, (qpos, lbl) in enumerate(events):
            ex = x_left + qpos * q_step
            # Clamp pill inside chart bounds
            pw = max(84, len(lbl) * 6.4 + 16)
            px = max(x_left + 4, min(x_right - pw - 4, ex - pw / 2))
            py = ly + (7 if k % 2 == 0 else 25)
            parts.append(f'<rect x="{px:.1f}" y="{py}" width="{pw:.1f}" height="21" rx="6" fill="#132330" stroke="{col}" stroke-width="1.1"/>')
            parts.append(f'<text x="{px + pw/2:.1f}" y="{py + 14}" text-anchor="middle" class="mono" fill="{INK}" font-size="9.8">{escape(lbl)}</text>')

    stats = load_stats()
    parts.append(f'<text x="36" y="794" class="mono" fill="{DIM}" font-size="11">Data grounded in {stats["total"]} curated primary sources ({escape(stats["cutoff_date"])}). Closed-lab entries reflect official disclosures only.</text>')
    write_svg("swimlanes-labs.svg", w, h, "\n  ".join(parts), "Twelve frontier labs swimlane diagram across 2025 to December 2026")


def gen_timeline_trajectory_svg():
    """5-Era Evolution Trajectory + Real Quarterly Publication Velocity from curated sources."""
    stats = load_stats()
    q_counts = stats["by_quarter_25_26"]
    q4_count = q_counts.get("2026-Q4", 0)

    w, h = 1240, 680
    parts = [
        f'<text x="36" y="38" class="eyebrow mono">PLATE 05 · EVOLUTION TRAJECTORY &amp; QUARTERLY VELOCITY (2016 → {escape(stats["cutoff_date"][:7])})</text>',
        f'<text x="36" y="64" class="title" font-size="22">Five Eras of Agentic RL Training Gyms &amp; Empirical Research Velocity</text>',
        f'<text x="36" y="86" class="sub" font-size="13">Upper: architectural phase shifts from stateless games to million-sandbox living worlds · Lower: {stats["total"]} indexed sources by quarter (2024 Q1–2026 Q4)</text>',
    ]

    eras = [
        ("ERA 1 · 2016–2022", "Classic Gym & Games", DIM,
         "OpenAI Gym / Gymnasium\nAtari, MuJoCo, NetHack\nreset/step five-tuple"),
        ("ERA 2 · 2023–2024", "Static Benchmarks & Sbx", SKY,
         "SWE-bench · WebArena · OSWorld\nτ-bench · E2B Firecracker\nMCP protocol · SWE-Gym"),
        ("ERA 3 · 2025 H1", "RLVR Single-Turn Boom", MINT,
         "DeepSeek-R1 · Tülu 3 · DAPO\nSearch-R1 · R2E-Gym · SWE-smith\nverl · AReaL · SkyRL · slime"),
        ("ERA 4 · 2025 H2–26 H1", "Multi-Turn Async & Synth", AMBER,
         "Harbor · OpenEnv · NeMo Gym\nForge · DSec · AgentENV\nDS-V3.2 1.8K · Qwen 800K tasks"),
        ("ERA 5 · 2026 H2–Q4", "Living Worlds & Security", CORAL,
         "ATIF v2 · OpenEnv 1.2 · INTELLECT-4\nAgentENV · ROCK · 1B+ · NPO · TreeChunk\nGoodhart 50K · FocalRL · EditRL · GRAFT"),
    ]

    # Horizontal trajectory line
    parts.append(f'<line x1="70" y1="152" x2="1170" y2="152" stroke="{MINT}" stroke-width="3" marker-end="url(#arrMint)"/>')

    for i, (et, title, col, desc) in enumerate(eras):
        ex = 36 + i * 238
        cx = ex + 112
        parts.append(f'<circle cx="{cx}" cy="152" r="9" fill="{BG}" stroke="{col}" stroke-width="3"/>')
        parts.append(f'<circle cx="{cx}" cy="152" r="3.5" fill="{col}"/>')
        parts.append(f'<text x="{cx}" y="130" text-anchor="middle" class="mono" fill="{col}" font-size="10.5" font-weight="700">{escape(et)}</text>')
        parts.append(f'<rect x="{ex}" y="176" width="224" height="122" rx="11" class="card"/>')
        parts.append(f'<rect x="{ex}" y="176" width="224" height="4" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{ex+12}" y="202" class="title" font-size="14">{escape(title)}</text>')
        for j, ln in enumerate(desc.splitlines()):
            parts.append(f'<text x="{ex+12}" y="{225 + j*20}" class="sub" font-size="11.5">{escape(ln)}</text>')

    # Lower panel: Real Quarterly Bar + Cumulative Trend Chart
    parts.append(f'<rect x="36" y="330" width="1168" height="316" rx="12" fill="#0d1822" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="56" y="358" class="mono" fill="{SKY}" font-size="11.5" font-weight="700">INDEXED RESEARCH VELOCITY · 2024 Q1 – 2026 Q4 (CORPUS: {stats["total"]} SOURCES, {stats["year_2026"]} IN 2026)</text>')
    parts.append(f'<text x="56" y="378" class="sub" font-size="11.5">Bars: new landmark papers, frameworks, gyms &amp; lab disclosures per quarter · Curve: cumulative corpus growth</text>')

    q_order = [
        "2024-Q1", "2024-Q2", "2024-Q3", "2024-Q4",
        "2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4",
        "2026-Q1", "2026-Q2", "2026-Q3", "2026-Q4",
    ]
    vals = [q_counts.get(q, 0) for q in q_order]
    max_v = max(vals) or 1
    cum = []
    running = stats["total"] - sum(vals)  # pre-2024 or undated seed papers in corpus
    for v in vals:
        running += v
        cum.append(running)
    max_c = max(cum) or 1

    chart_x, chart_y, chart_w, chart_h = 84, 405, 1080, 185
    # Dynamic horizontal gridlines scaling cleanly with max_v
    tick_step = 20 if max_v <= 80 else (25 if max_v <= 125 else 50)
    y_cap = max(tick_step, ((max_v + tick_step - 1) // tick_step) * tick_step)
    for tick in range(0, y_cap + 1, tick_step):
        ty = chart_y + chart_h - (tick / y_cap) * chart_h
        parts.append(f'<line x1="{chart_x}" y1="{ty:.1f}" x2="{chart_x + chart_w}" y2="{ty:.1f}" stroke="{BORDER}" stroke-width="0.8" stroke-dasharray="3 4"/>')
        parts.append(f'<text x="{chart_x - 10}" y="{ty + 4:.1f}" text-anchor="end" class="mono" fill="{DIM}" font-size="10">{tick}</text>')

    slot = chart_w / len(q_order)
    pts = []
    for i, (q, v, c) in enumerate(zip(q_order, vals, cum)):
        bx = chart_x + i * slot + 18
        bw = slot - 36
        bh = (v / y_cap) * chart_h
        by = chart_y + chart_h - bh
        bcol = SKY if q.startswith("2024") else (MINT if q.startswith("2025") else AMBER)
        if q == "2026-Q4":
            bcol = CORAL
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="5" fill="{bcol}" fill-opacity="0.82"/>')
        parts.append(f'<text x="{bx + bw/2:.1f}" y="{by - 6:.1f}" text-anchor="middle" class="mono" fill="{INK}" font-size="11" font-weight="700">{v}</text>')
        parts.append(f'<text x="{bx + bw/2:.1f}" y="{chart_y + chart_h + 18}" text-anchor="middle" class="mono" fill="{DIM}" font-size="10.5">{q}</text>')
        # Cumulative line point
        cx_p = bx + bw / 2
        cy_p = chart_y + chart_h - (c / max_c) * (chart_h - 14)
        pts.append((cx_p, cy_p, c))

    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    parts.append(f'<polyline points="{poly}" fill="none" stroke="{VIOLET}" stroke-width="2.4"/>')
    for x, y, c in pts:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{BG}" stroke="{VIOLET}" stroke-width="2.2"/>')
    lx, ly, lc = pts[-1]
    parts.append(f'<text x="{lx - 8:.1f}" y="{ly - 10:.1f}" text-anchor="end" class="mono" fill="{VIOLET}" font-size="11" font-weight="700">Cumulative: {lc} sources</text>')

    parts.append(f'<text x="56" y="633" class="mono" fill="{DIM}" font-size="10.5">Note: 2026-Q4 covers Oct 1 – {escape(stats["cutoff_date"])} ({q4_count} frontier breakthroughs incl. AgentENV/ROCK papers, 1B+ Runtime, Goodhart 50K, NPO, Miles 0.2.1 &amp; INTELLECT-4).</text>')
    write_svg("timeline-trajectory.svg", w, h, "\n  ".join(parts), "Five-era evolution trajectory and quarterly research velocity of Agentic RL gyms")


def gen_rollout_pulse_gif():
    """Generate a smooth, crisp animated GIF for GitHub README & Docs (guaranteed animation everywhere)."""
    W, H = 1120, 460
    N_FRAMES = 40

    def load_font(paths, size):
        for p in paths:
            if Path(p).exists():
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
        return ImageFont.load_default()

    MONO_FONTS = [
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/SFNSMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ]
    SANS_FONTS = [
        "/System/Library/Fonts/HelveticaNeue.ttc",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    f_eyebrow = load_font(MONO_FONTS, 12)
    f_title = load_font(SANS_FONTS, 23)
    f_card_t = load_font(SANS_FONTS, 15)
    f_card_s = load_font(SANS_FONTS, 12)
    f_mono = load_font(MONO_FONTS, 11)
    f_big = load_font(MONO_FONTS, 15)

    C_BG = (10, 17, 24)
    C_PANEL = (18, 32, 45)
    C_BORDER = (38, 62, 82)
    C_INK = (236, 244, 248)
    C_DIM = (142, 168, 186)
    C_MINT = (46, 230, 184)
    C_SKY = (88, 180, 255)
    C_AMBER = (245, 176, 65)
    C_VIOLET = (177, 140, 255)
    C_CORAL = (255, 118, 118)
    C_LIME = (155, 229, 100)

    nodes = [
        (36, 94, 180, 116, C_MINT, "01 · TASK SUPPLY", "Harbor / Env Hub", "SWE · CLI · GUI · MCP", "env > task > traj"),
        (252, 94, 186, 116, C_SKY, "02 · SANDBOX FORK", "Firecracker microVM", "DSec · AgentENV · E2B", "<50ms snap fork"),
        (474, 94, 192, 116, C_AMBER, "03 · HARNESS + TITO", "LLM Gateway Proxy", "Claude Code · Codex", "Exact token + logp"),
        (702, 94, 176, 116, C_VIOLET, "04 · VERIFIER", "Isolated Runtime", "test.sh · Lean · Cert", "gold=1 · no-op=0"),
        (914, 94, 170, 116, C_CORAL, "05 · TRAINER", "Async RL + R3", "CISPO · Laminar · OPD", "Staleness <= eta"),
    ]

    # Polyline helper for animated pulses
    def sample_poly(pts, t):
        segs = []
        total = 0.0
        for a, b in zip(pts, pts[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            segs.append((a, b, d))
            total += d
        dist = (t % 1.0) * total
        for a, b, d in segs:
            if dist <= d or d == 0:
                r = dist / d if d else 0
                return (a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r)
            dist -= d
        return pts[-1]

    forward_segs = [
        ([(216, 152), (252, 152)], C_MINT),
        ([(438, 152), (474, 152)], C_SKY),
        ([(666, 152), (702, 152)], C_AMBER),
        ([(878, 152), (914, 152)], C_VIOLET),
    ]
    sync_poly = [(999, 210), (999, 240), (1055, 240), (1055, 378), (130, 378), (130, 312), (252, 312)]
    inf_poly = [(570, 210), (570, 240), (390, 240), (390, 266)]
    buf_poly = [(790, 210), (790, 240), (692, 240), (692, 266)]

    frames = []
    for fidx in range(N_FRAMES):
        t = fidx / N_FRAMES
        img = Image.new("RGB", (W, H), C_BG)
        dr = ImageDraw.Draw(img)

        # Outer border
        dr.rounded_rectangle([2, 2, W - 3, H - 3], radius=16, outline=C_BORDER, width=2)

        # Header
        dr.text((36, 26), "AGENTIC RL GYM ATLAS  //  LIVE ASYNC ROLLOUT, SNAPSHOT-FORK & WEIGHT-SYNC TELEMETRY", fill=C_AMBER, font=f_eyebrow)
        dr.text((36, 48), "Five-Layer Decoupled Training World: Sandbox Fork -> TITO Gateway -> Isolated Verifier -> RDMA Sync", fill=C_INK, font=f_title)

        # Active stage highlight pulse
        active_idx = int(t * 5) % 5

        for idx, (x, y, nw, nh, col, tag, title, sub, foot) in enumerate(nodes):
            outline_col = col if idx == active_idx else C_BORDER
            outline_w = 2 if idx == active_idx else 1
            dr.rounded_rectangle([x, y, x + nw, y + nh], radius=12, fill=C_PANEL, outline=outline_col, width=outline_w)
            dr.rounded_rectangle([x + 1, y + 1, x + nw - 1, y + 6], radius=3, fill=col)
            dr.text((x + 12, y + 16), tag, fill=col, font=f_mono)
            dr.text((x + 12, y + 38), title, fill=C_INK, font=f_card_t)
            dr.text((x + 12, y + 62), sub, fill=C_DIM, font=f_card_s)
            dr.rounded_rectangle([x + 10, y + 84, x + nw - 10, y + 106], radius=5, fill=(11, 20, 29), outline=C_BORDER, width=1)
            dr.text((x + 18, y + 89), foot, fill=C_INK, font=f_mono)

        # Bottom boxes
        # Weight Sync box
        dr.rounded_rectangle([36, 272, 216, 352], radius=10, fill=(27, 20, 30), outline=C_CORAL, width=1)
        dr.text((48, 282), "WEIGHT SYNC (RDMA)", fill=C_CORAL, font=f_mono)
        dr.text((48, 302), "P2P / Broadcast", fill=C_INK, font=f_card_t)
        dr.text((48, 326), "1T in ~20s | <5s", fill=C_DIM, font=f_card_s)

        # Inference Pool
        dr.rounded_rectangle([252, 266, 530, 358], radius=12, fill=C_PANEL, outline=C_BORDER, width=1)
        dr.rounded_rectangle([253, 267, 529, 272], radius=3, fill=C_SKY)
        dr.text((266, 280), "INFERENCE POOL (PD-SPLIT)", fill=C_SKY, font=f_mono)
        dr.text((266, 300), "vLLM / SGLang + Sticky KV", fill=C_INK, font=f_card_t)
        dr.text((266, 324), "Laminar version-consistent | MoE R3", fill=C_DIM, font=f_card_s)

        # Replay Buffer
        dr.rounded_rectangle([566, 266, 818, 358], radius=12, fill=C_PANEL, outline=C_BORDER, width=1)
        dr.rounded_rectangle([567, 267, 817, 272], radius=3, fill=C_AMBER)
        dr.text((580, 280), "EXPERIENCE BUFFER", fill=C_AMBER, font=f_mono)
        dr.text((580, 300), "Windowed FIFO + Staleness", fill=C_INK, font=f_card_t)
        dr.text((580, 324), "Env mask=0 | TIS / MIS / CISPO", fill=C_DIM, font=f_card_s)

        # Governance box
        dr.rounded_rectangle([854, 266, 1084, 358], radius=12, fill=(15, 29, 28), outline=C_LIME, width=1)
        dr.text((868, 280), "SAFETY & GOVERNANCE", fill=C_LIME, font=f_mono)
        dr.text((868, 300), "CoT Monitor + Honeypots", fill=C_INK, font=f_card_t)
        dr.text((868, 324), "Egress deny | GRAFT | reverify", fill=C_DIM, font=f_card_s)

        # Draw connectors & arrowheads
        for pts, col in forward_segs:
            dr.line(pts, fill=col, width=3)
            ex, ey = pts[-1]
            dr.polygon([(ex, ey), (ex - 8, ey - 5), (ex - 8, ey + 5)], fill=col)

        for pts, col in [(inf_poly, C_SKY), (buf_poly, C_VIOLET), (sync_poly, C_CORAL)]:
            dr.line(pts, fill=col, width=2)
        dr.line([(818, 312), (854, 312)], fill=C_LIME, width=2)

        # Animated glowing packets on every path
        for idx, (pts, col) in enumerate(forward_segs):
            px, py = sample_poly(pts, (t * 2.0 + idx * 0.25) % 1.0)
            dr.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col, outline=(255, 255, 255))

        for pts, col, phase in [(inf_poly, C_SKY, 0.1), (buf_poly, C_VIOLET, 0.5), (sync_poly, C_CORAL, 0.0), (sync_poly, C_CORAL, 0.5)]:
            px, py = sample_poly(pts, (t + phase) % 1.0)
            dr.ellipse([px - 5, py - 5, px + 5, py + 5], fill=col, outline=(255, 255, 255))

        # Bottom live telemetry HUD bar
        step_v = 1042 + (fidx // 10)
        sbx_v = 378400 + int(2200 * math.sin(t * 2 * math.pi))
        kl_v = 0.0068 + 0.0005 * math.cos(t * 2 * math.pi)
        gpu_v = 72.3 + 2.4 * math.sin(t * 2 * math.pi)

        hud = [
            (f"POLICY v{step_v}", "Async Weight Sync", C_CORAL),
            (f"{sbx_v:,} LIVE", "Concurrent Sandboxes (DSec)", C_MINT),
            (f"KL {kl_v:.4f}", "Train-Rollout Parity (R3)", C_SKY),
            (f"GPU {gpu_v:.1f}%", "Duty Cycle (Decoupled)", C_AMBER),
        ]
        for i, (val, lbl, col) in enumerate(hud):
            hx = 36 + i * 265
            dr.rounded_rectangle([hx, 396, hx + 250, 444], radius=8, fill=(12, 22, 32), outline=C_BORDER, width=1)
            dr.text((hx + 12, 403), val, fill=col, font=f_big)
            dr.text((hx + 12, 424), lbl, fill=C_DIM, font=f_mono)

        frames.append(img.convert("P", palette=Image.ADAPTIVE, colors=128))

    out_gif = ASSETS / "rollout-pulse.gif"
    frames[0].save(
        out_gif,
        save_all=True,
        append_images=frames[1:],
        duration=85,
        loop=0,
        optimize=True,
    )
    print(f"Generated {out_gif.name} ({out_gif.stat().st_size // 1024} KB, {N_FRAMES} frames)")


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    gen_mark()
    gen_hero_flow_svg()
    gen_architecture_5layer_svg()
    gen_rollout_lifecycle_svg()
    gen_family_tree_svg()
    gen_swimlanes_labs_svg()
    gen_timeline_trajectory_svg()
    gen_rollout_pulse_gif()
    print("All visuals generated in", ASSETS)


if __name__ == "__main__":
    main()
