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

![Swift Cycle 2.0 project workflow from setup to verification, rework, documentation and optional handoff](docs/images/swift_cycle_capabilities_en.svg)

[Open the full map](docs/images/swift_cycle_capabilities_en.svg) · Work with one agent or a team. Independent API checks are optional.

<a id="active"></a>

## 🎯 Active skills · Chat commands

**In Swift Cycle 2.0** · Send one command in chat. Add a target and limits as needed. For v1.9.0 use [natural language](docs/MANUAL.md#active).

**Read-only checks**

- **[`$swift-cycle help`](docs/MANUAL.md#readonly-commands)** — List commands and permissions. Add `handoff` for help without transferring.
- **[`$swift-cycle status`](docs/MANUAL.md#project-setup)**<a id="project-setup"></a> — Check progress, blockers and next steps.
- **[`$swift-cycle health`](docs/MANUAL.md#health)**<a id="health"></a> — Check eight areas for gaps across the project.
- **[`$swift-cycle review`](docs/MANUAL.md#health)** — Review docs, code, architecture or a fixed PR revision without making changes.
- **[`$swift-cycle upgrade`](docs/MANUAL.md#readonly-commands)** — Assess a version change without installing it.
- **[`$swift-cycle cleanup`](docs/MANUAL.md#documentation)**<a id="documentation"></a> — Propose cleanup without moving or deleting files.
- **[`$swift-cycle accept`](docs/MANUAL.md#delivery)**<a id="delivery"></a> — Check evidence without signing off or closing tasks.

**Drafts unless you request edits**

- **[`$swift-cycle requirements`](docs/MANUAL.md#requirements)**<a id="requirements"></a> — Clarify requirements, impact and acceptance criteria.
- **[`$swift-cycle design`](docs/MANUAL.md#design)**<a id="design"></a> — Compare designs and preview interfaces when useful.
- **[`$swift-cycle plan`](docs/MANUAL.md#planning)**<a id="planning"></a> — Draft milestones, dependencies and sequencing.
- **[`$swift-cycle docs`](docs/MANUAL.md#documentation)** — Find documentation gaps and suggest edits.
- **[`$swift-cycle lessons`](docs/MANUAL.md#experience)**<a id="experience"></a> — Extract lessons supported by evidence.

**Can change files or chats**

- **[`$swift-cycle init`](docs/MANUAL.md#project-setup)** — Initialize missing essentials without binding the project.
- **[`$swift-cycle adopt`](docs/MANUAL.md#project-setup)** — Integrate ongoing use into project instructions without initialization.
- **[`$swift-cycle implement`](docs/MANUAL.md#implementation)**<a id="implementation"></a> — Deliver one work package, a milestone or an agreed goal. Delegate when needed, verify and retest.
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

- **Starting work** — Review progress and lessons before taking over, resuming work or making changes.
- **Hidden assumptions** — Even when tests pass, look for assumptions the requirements, design and tests may all have missed.
- **Reuse** — Before adding a feature or refactoring, check whether existing code can be reused or extended.
- **Impact analysis** — Identify callers, tests and instructions affected by the change.
- **Immediate verification** — After each small step, start by testing the part most likely to break.
- **Issue tracking** — Log confirmed defects, failures in agreed checks and delivery blockers, then verify any fixes.
- **Documentation updates** — When progress or behavior changes, update only the affected tasks, design notes and instructions.
- **Capturing lessons** — Record when a useful approach applies and why it worked.
- **Continuing work** — Keep going while the goal, scope and permissions hold, pausing when a change calls for your decision.
- **Completion checks** — Check results, supporting evidence and any required human confirmation against the acceptance criteria.

**Targeted checks**

- **Temporary files and recovery** — Check scratch space before writing and recovery options before cleanup.
- **Binding and record protection** — Preserve project rules and trace missing records before rebuilding.
- **Visual explanations** — Compare alternatives and provide an interactive example when requested.
- **External reviews and tools** — Compare prior findings on request without scheduling checks.
- **Durable names** — Name long-lived modules and tests by responsibility.
- **Technical debt** — Check patches and duplication when closing a code milestone.
- **Startup checks** — Check callers, packaging and rollback when startup changes.
- **Instructions and records** — Look for stale instructions and duplicate records at handover.

<a id="governance-boundaries"></a>

These steps run only during a task, never in the background. Read-only requests produce findings only. Edits and fixes stay within your authorization.

[See when each step runs and what it can change](docs/MANUAL.md#automatic)

<a id="codex"></a>
<a id="quick-start"></a>

## 🚀 Install and try it

In 2.0, basic project work needs no scripts. Optional [evidence checks](skills/swift-cycle/references/verification.md) and the Windows project lookup fallback use Node.js 24 LTS or a compatible version, with no Python or npm dependencies.

**For one Codex project**, run this in the project root to install from the default branch. If you have an existing copy, follow [update and rollback](docs/compatibility.md#codex-installation-and-rollback) first. Keep a single active copy.

```sh
npx skills add Solismuchengxue/skill_swift_cycle --skill swift-cycle --agent codex --copy
```

**For a fixed user-wide install** on Windows, choose the following GitHub CLI command for [v2.0.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.0.0). Use just one of these methods.

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v2.0.0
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

### 🔄 Move to a new chat

In a saved local project, send this line without backticks.

```text
$swift-cycle handoff
```

You can also select Swift Cycle from the skill menu and type one space followed by `handoff`. The new chat verifies receipt and authorization before archiving only the original. [Requirements](docs/MANUAL.md#handoff)

### ⚙️ Use it on future tasks

To keep using Swift Cycle, ask the agent to add it to the project’s `AGENTS.md` and preserve existing rules.

[Project setup](docs/MANUAL.md#project-setup) explains how to adopt the skill, initialize project files and enable automatic maintenance of progress notes and lessons. You can choose each separately. Installation alone enables none of them. When [adopting in an existing project](docs/milestones/M17_PLAN.md#field-binding), update the relevant instructions in place and keep project-specific exceptions.

The [M20 update](docs/milestones/M20_PLAN.md) keeps [M19](docs/milestones/M19_PLAN.md) package checks with the installer. Check progress using relevant evidence. Before maintenance in a new chat, on a new task, after an update, or when moving from review to edits, reread the full entry and only the references you need.

The [M21 source changes](docs/milestones/M21_PLAN.md) check the first task when setup, access or version availability changes. A maintainer test alone cannot show that a new user can follow the instructions.

For maintenance or a focused review, read the full skill entry before opening the relevant references. Recover any missing sections if the output is truncated. Maintainers can [compare captured text with the entry](tools/README.md#复核技能入口读取).

<a id="compatibility-and-boundaries"></a>
<a id="help"></a>

[Common questions](docs/MANUAL.md#help) · [Compatibility and limits](docs/MANUAL.md#compatibility-and-boundaries)

<a id="repository-layout"></a>
<a id="lint"></a>

## 📚 Further reading

<a id="roadmap"></a>

[Roadmap](docs/ROADMAP.md) · [Current work](TODO.md) · [Version and installation checks](docs/compatibility.md#status)

**[2.0 roadmap](docs/ROADMAP.md#cycle-2)** · Swift Cycle combines implementation, review and optional API checks. Check existing bindings and back up each installation before retiring an entry. See the [migration scope](docs/milestones/M22_PLAN.md).

[M14](docs/milestones/M14_PLAN.md#current-candidates) traces status updates to the original task and distinguishes a visual preview from a prototype you can try.

The [M15 pilot](docs/milestones/M15_PLAN.md) starts a status update with the result, what remains unverified and the next step. Before editing, taking over or resuming work, read both project records in full. The [five source changes](docs/milestones/M15_PLAN.md#usage-candidates) came after the [usage comparison](docs/milestones/M15_PLAN.md#w9-second).

The [M17 source changes](docs/milestones/M17_PLAN.md#adaptation) follow project-specific records, trace open tasks through edits and check each acceptance claim against evidence for the relevant version and scope. If later work depends on temporary files, [check their location and references](docs/milestones/M17_PLAN.md#field-materials) before closing the task. [Maintenance checks](docs/milestones/M17_PLAN.md#field-candidates) cover naming, launch paths, leftover code and stale instructions. Snapshot tools remain optional.

Maintainers can run Skill Lint locally to check the skill package, links, templates and both language editions. The PR workflow runs structure checks, regression tests and a [documentation comparison](tools/README.md#incremental) against the first parent. Official format validation stays local.

- [User manual](docs/MANUAL.md) — Prompts, expected results and write permissions
- [GitHub collaboration](docs/MANUAL.md#github-collaboration) — Keep work local or link a task to a draft PR.
- [Design](DESIGN.md) — How the agent uses project records
- [Lint and tests](tools/README.md) — Run local checks

<a id="license"></a>

[MIT License](LICENSE)

## ⭐ Star History

[![Star History](https://api.star-history.com/svg?repos=Solismuchengxue/skill_swift_cycle&type=Date)](https://github.com/Solismuchengxue/skill_swift_cycle/stargazers)
