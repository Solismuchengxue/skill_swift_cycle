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

![Swift Cycle v1.9.0 covers project workflows, health and upgrade reviews alongside repository tools and external checks](docs/images/swift_cycle_capabilities_en.svg)

<a id="active"></a>

## 🎯 Active skills · What you can ask for

Select Swift Cycle and describe the task. You can try it once without adopting it for the project.

- **[Project setup](docs/MANUAL.md#project-setup)**<a id="project-setup"></a> — “Initialize this project, reuse the existing docs and preserve past records.”
- **[Project handoff](docs/MANUAL.md#project-setup)** — “Check where we left off and tell me where to resume.”
- **[Project health](docs/MANUAL.md#health)**<a id="health"></a> — “List outdated instructions and broken links without changing any files.”
- **[Requirements](docs/MANUAL.md#requirements)**<a id="requirements"></a> — “Which features and acceptance criteria would this change affect?”
- **[Design](docs/MANUAL.md#design)**<a id="design"></a> — “Map the module dependencies and suggest where to start this refactor.”
- **[Planning](docs/MANUAL.md#planning)**<a id="planning"></a> — “Break the next milestone into tasks I can verify separately and put them in order.”
- **[Implementation](docs/MANUAL.md#implementation)**<a id="implementation"></a> — “Continue with the agreed plan and verify each step as you go.”
- **[Documentation](docs/MANUAL.md#documentation)**<a id="documentation"></a> — “Consolidate the installation instructions and link to them from the other pages.”
- **[Lessons learned](docs/MANUAL.md#experience)**<a id="experience"></a> — “Turn this investigation into a set of checks we can reuse next time.”
- **[Acceptance and delivery](docs/MANUAL.md#delivery)**<a id="delivery"></a> — “Compare the results with the acceptance criteria and flag anything still open before delivery.”

[See all prompts and what each one can change](docs/MANUAL.md#active)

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

<a id="governance-boundaries"></a>

These steps run only during a task, never in the background. Read-only requests produce findings only. Edits and fixes stay within your authorization.

[See when each step runs and what it can change](docs/MANUAL.md#automatic)

<a id="codex"></a>
<a id="quick-start"></a>

## 🚀 Install and try it

For a fresh install of v1.9.0 in Codex on Windows, use PowerShell 7 and a GitHub CLI that supports `gh skill install`. If you already have a copy, check the [update and rollback steps](docs/compatibility.md#codex-installation-and-rollback) first.

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v1.9.0
```

<a id="claude-code"></a>
<a id="github-copilot"></a>

[Claude Code, GitHub Copilot and other installation options](docs/MANUAL.md#quick-start)

<a id="first-task"></a>
<a id="first-use"></a>

### 👋 Try a read-only handoff

Open a project with progress notes and a work log. Select Swift Cycle and send this request.

> Where did we stop? What did we verify, and what still needs a decision? Read only.

The agent should point to the records behind its answer. If the records are missing, it should tell you what it needs.

<a id="example-delivery-loops"></a>
<a id="preview"></a>

**Sample answer** · In a [read-only handoff](docs/MANUAL.md#preview), the agent flagged a missing test for the year 2100 and kept the stage open.

### 🔄 Move to a new chat (source version)

In a saved local project, send this line without backticks.

```text
$swift-cycle handoff
```

If you installed Swift Cycle from the M14 source, you can also select Swift Cycle from the skill menu and add one space and `handoff`. The new chat verifies receipt before archiving only the original. [Requirements](docs/MANUAL.md#handoff) · Unavailable in v1.9.0.

### ⚙️ Use it on future tasks

To keep using Swift Cycle, ask the agent to add it to the project’s `AGENTS.md` and preserve existing rules.

[Project setup](docs/MANUAL.md#project-setup) explains how to adopt the skill, initialize project files and enable automatic maintenance of progress notes and lessons. You can choose each separately. Installation alone enables none of them. When [adopting in an existing project](docs/milestones/M17_PLAN.md#field-binding), update the relevant instructions in place and keep project-specific exceptions.

<a id="compatibility-and-boundaries"></a>
<a id="help"></a>

[Common questions](docs/MANUAL.md#help) · [Compatibility and limits](docs/MANUAL.md#compatibility-and-boundaries)

<a id="repository-layout"></a>
<a id="lint"></a>

## 📚 Further reading

<a id="roadmap"></a>

[Roadmap](docs/ROADMAP.md) · [Current work](TODO.md) · [Version and installation checks](docs/compatibility.md#status)

The [unreleased M14 changes](docs/milestones/M14_PLAN.md#current-candidates) trace status updates back to the original task and distinguish a visual preview from a prototype you can try. They are not included in v1.9.0.

The [M15 pilot](docs/milestones/M15_PLAN.md) starts a status update with the result, what remains unverified and the next step. Before editing, taking over or resuming work, read both project records in full. The [five source changes](docs/milestones/M15_PLAN.md#usage-candidates) came after the [usage comparison](docs/milestones/M15_PLAN.md#w9-second).

The [M17 source changes](docs/milestones/M17_PLAN.md#adaptation) follow project-specific records, trace open tasks through edits and check each acceptance claim against evidence for the relevant version and scope. If later work depends on temporary files, [check their location and references](docs/milestones/M17_PLAN.md#field-materials) before closing the task. [Maintenance checks](docs/milestones/M17_PLAN.md#field-candidates) cover naming, launch paths, leftover code and stale instructions. Snapshot tools remain optional.

Maintainers can run Skill Lint locally to check the skill package, links, templates and both language editions. The PR workflow runs structure checks, regression tests and a [documentation comparison](tools/README.md#incremental) against the first parent. Official format validation stays local.

- [User manual](docs/MANUAL.md) — Prompts, expected results and write permissions
- [GitHub collaboration](docs/MANUAL.md#github-collaboration) — Optional in the source version. Keep work local or link a task to a draft PR.
- [Design](DESIGN.md) — How the agent uses project records
- [Lint and tests](tools/README.md) — Run local checks

<a id="license"></a>

[MIT License](LICENSE)

## ⭐ Star History

[![Star History](https://api.star-history.com/svg?repos=Solismuchengxue/skill_swift_cycle&type=Date)](https://github.com/Solismuchengxue/skill_swift_cycle/stargazers)
