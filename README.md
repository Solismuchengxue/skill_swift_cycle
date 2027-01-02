<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/brand/logo_dark.svg">
  <img src="docs/images/brand/logo_light.svg" width="96" height="96" alt="Swift Cycle spiral logo">
</picture>

# Swift Cycle

Swift Cycle helps a coding agent pick up an existing project, track changes and check what’s ready to deliver.

[简体中文](README.zh-CN.md) · [Active skills](#active) · [Passive skills](#automatic) · [Install](#quick-start) · [Manual](docs/MANUAL.md) · [Sample answer](#preview) · [Roadmap](docs/ROADMAP.md)

<a id="why-swift-cycle"></a>
<a id="loop-engineering"></a>
<a id="ai-skill-capabilities"></a>
<a id="what-this-project-demonstrates"></a>
<a id="features"></a>
<a id="capability-map"></a>

## 🧩 How the pieces fit together

![Swift Cycle 2.3 project workflow from setup to verification, rework, documentation and optional handoff](docs/images/swift_cycle_capabilities_en.svg)

[Open the full map](docs/images/swift_cycle_capabilities_en.svg) · Work with one agent or a team. Independent API checks are optional.

<a id="active"></a>

## 🎯 Active skills · Chat commands

**In Swift Cycle 2.3** · Send one command in chat. Add a target and limits as needed. For v1.9.0 use [natural language](docs/MANUAL.md#active).

**Read-only checks**

- **[`$swift-cycle help`](docs/MANUAL.md#readonly-commands)** — List commands and permissions. Add `handoff` for help without transferring.
- **[`$swift-cycle status`](docs/MANUAL.md#project-setup)**<a id="project-setup"></a> — Check progress, blockers and next steps.
- **[`$swift-cycle health`](docs/MANUAL.md#health)**<a id="health"></a> — Check eight areas for gaps across the project.
- **[`$swift-cycle review`](docs/MANUAL.md#health)** — Review docs, code, architecture or a fixed PR revision without making changes.
- **[`$swift-cycle upgrade`](docs/MANUAL.md#readonly-commands)** — Assess a version change without installing it.
- **[`$swift-cycle cleanup`](docs/MANUAL.md#documentation)**<a id="documentation"></a> — Check what still uses the files and how to recover them. Nothing is moved or deleted.
- **[`$swift-cycle accept`](docs/MANUAL.md#delivery)**<a id="delivery"></a> — Check evidence without signing off or closing tasks.

**Drafts unless you request edits**

- **[`$swift-cycle requirements`](docs/MANUAL.md#requirements)**<a id="requirements"></a> — Clarify requirements, impact and acceptance criteria.
- **[`$swift-cycle design`](docs/MANUAL.md#design)**<a id="design"></a> — Compare designs and preview interfaces when useful.
- **[`$swift-cycle plan`](docs/MANUAL.md#planning)**<a id="planning"></a> — Draft milestones, dependencies and sequencing.
- **[`$swift-cycle docs`](docs/MANUAL.md#documentation)** — Find documentation gaps and suggest edits.
- **[`$swift-cycle lessons`](docs/MANUAL.md#experience)**<a id="experience"></a> — Extract lessons supported by evidence.

**Project changes**

- **[`$swift-cycle init`](docs/MANUAL.md#project-setup)** — Initialize missing essentials without binding the project.
- **[`$swift-cycle adopt`](docs/MANUAL.md#project-setup)** — Integrate ongoing use into project instructions without initialization.
- **[`$swift-cycle implement`](docs/MANUAL.md#implementation)**<a id="implementation"></a> — Deliver one work package, a milestone or an agreed goal. Delegate when needed, verify and retest.

**Chat transfer · send alone**

- **[`$swift-cycle handoff`](docs/MANUAL.md#handoff)** — Send alone to create a successor chat. The source is archived after confirmed receipt.

**Optional independent API**

- **[`$swift-cycle api`](docs/MANUAL.md#api-commands)** — Check settings or switch request preparation on or off. Sending requires separate approval.
- **[`$swift-cycle usage`](docs/MANUAL.md#api-commands)** — Inspect local token counts, estimated cost and pending reservations.

<a id="how-it-works"></a>
<a id="shared-truth-and-local-execution"></a>
<a id="proportional-delivery"></a>
<a id="automatic"></a>

## 🔄 Passive skills · What happens as you work

With Swift Cycle loaded, the agent applies the checks that fit the current task.

**Starting a task**

- **Starting work** — Review progress and lessons before taking over, resuming work or making changes.
- **Temporary files and recovery** — Check scratch space before writing and recovery options before cleanup.
- **Binding and record protection** — Preserve project rules and trace missing records before rebuilding.

**Analysis and design**

- **Hidden assumptions** — Even when tests pass, look for assumptions the requirements, design and tests may all have missed.
- **Reuse** — Before adding a feature or refactoring, check whether existing code can be reused or extended.
- **Visual explanations** — Compare alternatives and provide an interactive example when requested.
- **Impact analysis** — Check callers, tests and instructions. When you replace a feature, look for ways the old one could return.

**Implementation**

- **Immediate verification** — After each small step, start by testing the part most likely to break.
- **Issue tracking** — Log confirmed defects, failures in agreed checks and delivery blockers, then verify any fixes.
- **Durable names** — Name long-lived modules and tests by responsibility.
- **Startup checks** — Check callers, packaging and rollback when startup changes.

**Acceptance**

- **Completion checks** — Check results, supporting evidence and any required human confirmation against the acceptance criteria.
- **External reviews and tools** — Compare prior findings on request without scheduling checks.
- **Technical debt** — Check patches and duplication when closing a code milestone.

**Ongoing maintenance**

- **Documentation updates** — When progress or behavior changes, update only the affected tasks, design notes and instructions.
- **Capturing lessons** — Record when a useful approach applies and why it worked.
- **Continuing work** — Continue within the agreed scope until the goal is met. A nested task returns its result to the parent.
- **Instructions and records** — Look for stale instructions and duplicate records at handover.

<a id="governance-boundaries"></a>

These steps run only during a task, never in the background. Read-only requests produce findings only. Edits and fixes stay within your authorization.

[See when each step runs and what it can change](docs/MANUAL.md#automatic)

<a id="codex"></a>
<a id="quick-start"></a>

## 🚀 Install and try it

In 2.3, basic project work needs no scripts. Optional [evidence checks](skills/swift-cycle/references/verification.md) and the Windows project lookup fallback use Node.js 24 LTS or a compatible version, with no Python or npm dependencies.

**For one Codex project**, run this in the project root to install from the default branch. If you have an existing copy, follow [update and rollback](docs/compatibility.md#codex-installation-and-rollback) first. Keep a single active copy.

```sh
npx skills add Solismuchengxue/skill_swift_cycle --skill swift-cycle --agent codex --copy
```

**For a fixed user-wide install** on Windows, choose the following GitHub CLI command for [v2.3.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.3.0). Use just one of these methods.

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v2.3.0
```

<a id="claude-code"></a>
<a id="github-copilot"></a>

[Claude Code, GitHub Copilot and other installation options](docs/MANUAL.md#quick-start)

<a id="first-task"></a>
<a id="first-use"></a>

### 👋 First use · Check progress

Open a project with progress notes and a work log. Select Swift Cycle from the skill menu and send this request. This check leaves the current chat open.

> Where did we stop? What did we verify, and what still needs a decision? Read only.

The agent should point to the records behind its answer. If the records are missing, it should tell you what it needs.

<a id="example-delivery-loops"></a>
<a id="preview"></a>

**Sample answer** · In a [read-only handoff](docs/MANUAL.md#preview), the agent flagged a missing test for the year 2100 and kept the stage open.

**In 2.3** · Try “Show how switching paths affects latency. Leave the project unchanged.” The host may offer an isolated chat demo. Ask for text only to skip the demo.

### 🔄 Move to a new chat

In a saved local project, send this line without backticks.

```text
$swift-cycle handoff
```

You can also select Swift Cycle from the skill menu and type one space followed by `handoff`. The new chat verifies receipt and authorization before archiving only the original. [Requirements](docs/MANUAL.md#handoff)

**In 2.3** — A saved local project can have multiple folders. Both chats must use its primary folder and verify the same complete set of roots.

### ⚙️ Use it on future tasks

To keep using Swift Cycle, ask the agent to add it to the project’s `AGENTS.md` and preserve existing rules.

[Project setup](docs/MANUAL.md#project-setup) explains how to adopt the skill, initialize project files and enable automatic maintenance of progress notes and lessons. You can choose each separately. Installation alone enables none of them. When [adopting in an existing project](docs/milestones/M17_PLAN.md#field-binding), update the relevant instructions in place and keep project-specific exceptions.

Read the full entry in a new chat or work package, after updates, and when switching to edits, taking over or resuming interrupted work. If a tool reads the entry, make sure the model receives every line in order. Then read the relevant references from the same version. Before edits, takeover or recovery, read both project records separately. Reuse a complete read only within the same work package after checking that nothing relevant changed. A status check needs only the relevant evidence. Projects can enable [per-package checks](docs/MANUAL.md#implementation) separately.

<a id="compatibility-and-boundaries"></a>
<a id="help"></a>

[Common questions](docs/MANUAL.md#help) · [Compatibility and limits](docs/MANUAL.md#compatibility-and-boundaries)

<a id="repository-layout"></a>
<a id="lint"></a>

## 📚 Further reading

<a id="roadmap"></a>

[Roadmap](docs/ROADMAP.md) · [Current work](TODO.md) · [Version and installation checks](docs/compatibility.md#status)

**[Stable maintenance](docs/ROADMAP.md#stable-maintenance)** · Bug fixes and compatibility take priority. Feature expansion is on hold. When a file’s purpose changes, [Swift Cycle 2.3](TODO.md#稳定维护) checks what still depends on it and what could recreate it. It preserves evidence and recovery copies. See the [maintenance record](TODO.md#跨阶段跟进) for the entry fix and adoption decision.

**[Swift Cycle 2.1](docs/ROADMAP.md#cycle-21)** · Commands follow the same permission groups in the entry and both guides. In the 2.1.0 comparison, the entry and two required sections used 22.7% fewer UTF-8 bytes. [See the comparison and its limits](docs/milestones/M29_PLAN.md#native-pairs).

Maintainers can [check the entry text](tools/README.md#复核技能入口读取) and [walk through the first task](skills/swift-cycle/references/zh-CN.md#first-use-review). See [version history](docs/compatibility.md#status) for earlier comparisons and open questions.

Maintainers can run Skill Lint locally to check the skill package, links, templates and both language editions. The [PR workflow](tools/README.md#pr-checks) checks structure, runs regressions and [compares documentation](tools/README.md#incremental) against the first parent. [M30](docs/milestones/M30_PLAN.md#maintenance-decision) records the CI upgrade and the decisions on earlier tasks. Official format validation stays local.

- [User manual](docs/MANUAL.md) — Prompts, expected results and write permissions
- [GitHub collaboration](docs/MANUAL.md#github-collaboration) — Keep work local or link a task to a draft PR.
- [Design](DESIGN.md) — How the agent uses project records
- [Lint and tests](tools/README.md) — Run local checks

<a id="license"></a>

[MIT License](LICENSE)

## ⭐ Star History

[![Star History](https://api.star-history.com/svg?repos=Solismuchengxue/skill_swift_cycle&type=Date)](https://github.com/Solismuchengxue/skill_swift_cycle/stargazers)
