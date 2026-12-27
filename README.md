<div align="center">

# bigwalkdoe

**Secure, reproducible infrastructure and developer tooling for Linux operators.**

[![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=111827)](#)
[![Shell](https://img.shields.io/badge/Shell-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](#)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](#)
[![Rust](https://img.shields.io/badge/Rust-CE422B?style=for-the-badge&logo=rust&logoColor=white)](#)
[![MCP](https://img.shields.io/badge/MCP-8A2BE2?style=for-the-badge&logo=modelcontextprotocol&logoColor=white)](#)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](#)

</div>

---

Linux systems engineer building the layer between a machine and the people who operate it: dual-desktop Fedora workstations, backup and monitoring automation, read-only infrastructure diagnostics, and a governed security-operations control plane. Recent work leans into agent continuity, mobile and desktop control, MCP observability, and local-first tooling. The work spans the Spectre ecosystem and a set of commercial and open-source tools, with commercial products through Arcvanti.

## Latest Work

Newest public work, the projects to look at first.

• **[continuum](https://github.com/bigwalkdoe/continuum)**: Agent Continuity Infrastructure for durable memory, verifiable knowledge, and persistent operational state across AI agent sessions. Rust, Apache-2.0, alpha, and open-core.
• **[phonecut](https://github.com/bigwalkdoe/phonecut)**: A token-efficient mobile control plane for AI coding agents, with 18 MCP tools and a measured 72.5% reduction in screen-tree bytes. Rust, Apache-2.0, version 1.1.6.
• **[openeye](https://github.com/bigwalkdoe/openeye)**: An open-source Linux voice assistant that sees the screen, speaks, and controls the mouse and keyboard. Rust, experimental, MIT or Apache-2.0.
• **[mcpspy](https://github.com/bigwalkdoe/mcpspy)**: A local-first MCP traffic inspector, latency profiler, and token auditor in one Rust binary. It proxies stdio MCP traffic and records telemetry in SQLite. Version 0.2.5, proprietary.
• **[logcut](https://github.com/bigwalkdoe/logcut)**: Local-first stacktrace, runtime log, test, and compiler-error slicing for AI coding agents. It keeps the failure and drops the noise. Rust, proprietary, MCP and CLI.
• **[sessvault](https://github.com/bigwalkdoe/sessvault)**: Authenticated, read-safe web session access for AI agents. It captures browser sessions into an encrypted local vault and exposes domain-locked MCP tools. Rust, open-core, AES-256-GCM.
• **[spectre-suite](https://github.com/bigwalkdoe/spectre-suite)**: Linux maintenance, backup, and monitoring automation behind one truthful CLI, with a dispatch registry, local control plane, operator dashboard, Restic backups, and monitoring. Python, proprietary, commercial.

## What the work covers

Maturity labels reflect repository evidence, not a claim about every deployment. **Working** means the code exists and is usable in its documented scope. **Working, tested** means published with tests and CI. **Pre-production** means real foundations and active hardening, not production-ready. **Experimental** means early and not production-ready. **Commercial** means licensed for use, with deployment and support handled outside this profile.

| Area | Examples | Maturity |
|---|---|---|
| AI agent continuity and memory | continuum, spectre-agent | alpha; open-core |
| Commercial and licensed tools | spectre-suite, spectre-mcp | working; commercial |
| Mobile and desktop agent control | phonecut, openeye | working; experimental |
| MCP observability and context | mcpspy, logcut, ctxpane | working; read-only or proprietary |
| Security operations and compliance | anomaly, spectre-security, pqc-guard | pre-production; local tooling |
| Infrastructure automation | spectre-suite, spectre-backup, spectre-docker, spectre-k8s | working; commercial for Suite |
| Developer context slicing | treecut, logcut, agentcut | working; MCP and CLI |
| Web session access | sessvault | working; read-safe by default |

## The Positioning

**When a machine needs to be rebuilt, the tooling should already know how to undo it.**

Most Linux operations are sold as workflows. This is the substrate underneath them: reproducible desktops, honest backups, read-only diagnostics, and security operations that leave an audit trail. The goal is not to automate everything. The goal is to make the host observable, reversible, and boring in the ways that matter.

## More Projects

A mixed selection of the rest of the public work. This is the mix: AI tooling, infrastructure, security, and product work.

| Project | What it is | Status |
|------|---|---|
| [spectre-agent](https://github.com/bigwalkdoe/spectre-agent) | Autonomous AI engineering OS for Fedora, with agents, workflows, plugins, and a daemon | working; local tooling |
| [spectre-mcp](https://github.com/bigwalkdoe/spectre-mcp) | Read-only infrastructure operations MCP server for AI assistants, with gated suite actions | working; read-only by default |
| [spectre-desktop](https://github.com/bigwalkdoe/spectre-desktop) | Reversible, reproducible dual-desktop Fedora workstation with GNOME and KDE Plasma 6 | working; local tooling |
| [anomaly](https://github.com/bigwalkdoe/anomaly) | Governed security-operations control plane with engagements, scope, policy-aware execution, evidence, audit trails, and reporting | pre-production |
| [treecut](https://github.com/bigwalkdoe/treecut) | Local-first AST, call-graph, and git-diff context slicing for AI coding agents | working; MCP and CLI |
| [pqc-guard](https://github.com/bigwalkdoe/pqc-guard) | Deterministic scanner for quantum-vulnerable cryptography and secrets across Go, Python, Rust, Java, and C++ | working; local tooling |
| [agentcut](https://github.com/bigwalkdoe/agentcut) | One command to install and wire the context and log slicing tools into an agent | working; installer and wiring |
| [ctxpane](https://github.com/bigwalkdoe/ctxpane) | Local-first context daemon for MCP coding agents | working; local tooling |
| [flashport](https://github.com/bigwalkdoe/flashport) | Ephemeral localhost tunneling and live HTTP inspection for AI coding agents | working; local tooling |
| [spectre-backup](https://github.com/bigwalkdoe/spectre-backup) | Encrypted, automated, versioned backup platform for Linux workstations and servers | working; local-first |
| [spectre-docker](https://github.com/bigwalkdoe/spectre-docker) | Hardening bootstrap for fresh Ubuntu and Debian servers with Docker | working; local tooling |
| [spectre-k8s](https://github.com/bigwalkdoe/spectre-k8s) | Hardening bootstrap for fresh Ubuntu and Debian servers with single-node k3s | working; local tooling |
| [spectre-security](https://github.com/bigwalkdoe/spectre-security) | Defense-in-depth security baseline with compliance monitoring, drift detection, and SBOM generation | working; local tooling |
| [neon-data-heist](https://github.com/bigwalkdoe/neon-data-heist) | Top-down stealth heist game built with Phaser 3, TypeScript, and Vite | personal project |

## Toolbox

• **Backend and infrastructure:** FastAPI, PostgreSQL, Docker, Kubernetes (k3s), Prometheus, Grafana, Alertmanager
• **Systems and security:** Bash, Python, Rust, UFW, fail2ban, OPA, Restic
• **Also:** TypeScript, MCP (Model Context Protocol)

## Philosophy

> *"A host should be boring before it is clever."*
>
> Reproducible infrastructure, readable logs, and reversible changes are not bureaucratic extras. They are what make automation safe to run on a machine you care about.

• **Reversible by default.** Backups, rollback, preflight, and explicit reset paths come before destructive actions.
• **Small systems, clear boundaries.** Focused tools that compose, with one CLI or control plane as the source of truth instead of a monolith.
• **Read-only until trust is established.** Diagnostics first. Mutations behind confirmation and explicit gates.
• **Observability as a requirement.** Health, drift, backup age, and audit events are features, not afterthoughts.
• **Stewardship over spectacle.** Production-ready claims only when the deployment and operations are documented.

> *"Build the rails, not the train. Leave the host legible enough for the next person to take over."*

## Why Trust Matters

Security operations become credible when they can answer: what was in scope, who approved it, what ran, what evidence exists, and what changed?

Anomaly is the control plane for that question. It brings engagements, scope, policy-aware execution, evidence, audit trails, and reporting into one platform. It is pre-production and explicit about the gaps: tenancy enforcement, complete governed execution, hardened isolated runners, and end-to-end evidence integrity are still in progress. The foundation is there to be hardened, not marketed as finished.

## Licensing

Licensing is per project. Spectre Desktop is MIT. phonecut, continuum, and Anomaly are Apache-2.0. openeye is MIT or Apache-2.0. mcpspy, logcut, Spectre Suite, and Spectre MCP are proprietary; sessvault is open-core (Apache-2.0 community license, with proprietary NOTICE terms for commercial features). Check each public repository's LICENSE before use, modification, or redistribution. Third-party components keep their own licenses.

## Connect

• [Arcvanti](https://arcvanti.com): revenue-grade backend systems
• [Arcvanti Devtools](https://arcvanti-devtools.fly.dev/catalog/): commercial Spectre tools and licensing
• [GitHub](https://github.com/bigwalkdoe): the public repositories above

---

bigwalkdoe. Linux systems engineering, reproducible infrastructure, and developer tooling. Built for operators who need the host to remain trustworthy.
