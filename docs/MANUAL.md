# Swift Cycle user manual

[Home](../README.md) · [简体中文](MANUAL.zh-CN.md) · [Install](#quick-start) · [Active skills](#active) · [Passive skills](#automatic) · [Output](#preview) · [Help](#help) · [Roadmap](#roadmap) · [Lint](#lint)

<a id="features"></a>

## 📖 Tasks and examples

<a id="active"></a>

### 💬 Active skills

<a id="readonly-commands"></a>

**Read-only commands · 2.3**  Send one line or select Swift Cycle in the skill menu, type a space, then the command and its target.

- `$swift-cycle help` — List commands and their limits.
- `$swift-cycle status` — Check progress, blockers and next steps.
- `$swift-cycle health` — Check all eight areas and report gaps.
- `$swift-cycle review README.md` — Review only README.md.
- `$swift-cycle upgrade v2.3.0` — Assess differences against v2.3.0 without installing it.
- `$swift-cycle cleanup project folders` — Suggest cleanup without moving or deleting anything.
- `$swift-cycle accept current stage` — Assess evidence without signing off or closing tasks.

Ambiguous targets prompt a question. These queries do not run the project or write project files. `$swift-cycle help handoff` only explains usage. Sending `$swift-cycle handoff` alone starts a [chat transfer](../skills/swift-cycle/references/lifecycle-and-closeout.md#handoff). The receiving chat can archive the source after confirming receipt.

**In 2.3** · A reply may use an interactive demo in a permitted, isolated chat area outside the project. Strict read-only or no-file requests prevent file creation. Text-only requests get text. A simulation cannot verify real behavior.

<a id="task-commands"></a>

**Drafts by default** · Specify what to write before asking for edits.

- `$swift-cycle requirements bulk import` — Draft requirements and acceptance examples.
- `$swift-cycle design import page` — Propose a page layout.
- `$swift-cycle plan import feature` — Propose stages without starting development.
- `$swift-cycle docs README.md` — Suggest revisions.
- `$swift-cycle lessons recent troubleshooting` — Extract reusable lessons.

<a id="project-commands"></a>

**Project changes** · Confirm scope and permission first. Add “read only” for a proposal. Neither initialization nor adoption enables automatic record keeping.

- `$swift-cycle init` — Initialize this project without binding it.
- `$swift-cycle adopt` — Bind the project without initializing it.
- `$swift-cycle implement agreed import checks` — Implement and verify within the approved scope.

<a id="api-commands"></a>

### 🔌 Independent API and usage

Use these as chat commands. Ordinary development stays on the host. No key is needed.

- `$swift-cycle api status` checks the current task. Use `$swift-cycle api config` to inspect non-secret settings, `$swift-cycle api on` to allow preparation and `$swift-cycle api off` to revoke it. A new task, handoff or restart starts off.
- `$swift-cycle usage` reads local evidence. It separates recorded tokens, estimates and outstanding reservations. It never checks an account balance.

Switching on does not authorize spending. Each request needs a trusted launcher, a specific question, approved files, model, endpoint and budget. The [Node.js module](../skills/swift-cycle/scripts/api.mjs) supports Responses and Chat Completions. See [configuration and preview](../skills/swift-cycle/references/api.md#程序接口). Version 2.3 still accepts the v2.0.0 preview call. If a request times out, keep its reservation and investigate. Never paste a key into a chat or command. Both protocols have offline tests only.

<a id="first-task"></a>

Open a project with progress notes and a recent test report. Try a read-only handoff.

```text
$swift-cycle Pick up this work.
Can we close this stage?
Explain the evidence and risks.
Read only.
```

In **ChatGPT desktop**, type `@`, select **Swift Cycle / 快速螺旋**, and send the question. In the **Codex CLI or IDE extension**, include `$swift-cycle`.

You'll get a decision, the evidence behind it and any remaining risks. [See why passing tests can still leave a stage open](#preview).

[Setup](#project-setup) · [Health](#health) · [Requirements](#requirements) · [Design](#design) · [Planning](#planning)<br>
[Implementation](#implementation) · [Documentation](#documentation) · [Lessons](#experience) · [Delivery](#delivery)

**Ask directly.** Select the skill, copy the prompt under a task name and substitute your own file names. You can also ask in your own words.

**Version** · Commands use 2.3. [v1.9.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.9.0) adds the four prompts marked v1.9.0. Check which version your session loaded before using them. Start with a [read-only check](#health).

**Read only** uses existing evidence. **Writes** means the prompt requests project changes. Send it only if you intend those edits. Staging, committing, pushing, publishing and installing require separate permission.

<a id="project-setup"></a>

### 🚀 Project setup

<details>
<summary>Pick up work, adopt the skill or initialize a project · 6 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Check progress**<br>`Review progress without editing. What remains and what comes next?` | **Read only** · Current stage, open issues and next action |
| **Resume work**<br>`I switched worktrees. Check whether I can resume. No edits.` | **Read only** · Missing history, recovery sources and whether work can resume |
| **Adopt the skill**<br>`Add Swift Cycle to this project's AGENTS.md. Keep existing rules.` | **Writes** · Merge project instructions, create or reuse root `tmp/` and, in Git projects, add `/tmp/` to `.gitignore` if needed |
| **Before adoption · v1.9.0**<br>`We only use the TODO template. What would an upgrade change? Do not adopt the skill.` | **Read only** · Compare the template in use with project conventions and [assess migration needs](../skills/swift-cycle/references/governance-boundaries.md#version-impact) without binding the project |
| **Initialize**<br>`Initialize the project. Reuse existing docs and preserve the records.` | **Writes** · Provide the required docs and root TODO and DEVLOG |
| **Enable record maintenance**<br>`Enable automatic TODO and DEVLOG maintenance here. Keep the Git policy.` | **Writes** · Record the choice, fill eligible gaps and preserve history |

Initialization alone enables neither [adoption](../skills/swift-cycle/references/adoption-and-routing.md#两层显式性) nor [automatic maintenance](../skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检). Authorize each separately.

New Git projects track `TODO.md` and ignore `DEVLOG.md` and root `tmp/` by default. Existing projects keep their policy.

</details>

<a id="health"></a>

### 🔎 Project health

**[Focused review in 2.3](../skills/swift-cycle/references/development.md#focus-review)** · `$swift-cycle refactor-review import module` traces the implementation and its callers. `$swift-cycle pr-review PR #42 in this repository` checks the base and head commits, coverage and gaps. Both are read-only and post no comments.

<details>
<summary>Find gaps, assess upgrades and recheck fixes · 5 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Full check**<br>`Run a read-only project health check. Flag issues and unknowns.` | **Read only** · Location, evidence and impact across [eight areas](../skills/swift-cycle/references/governance-boundaries.md#project-health) |
| **Focused check**<br>`Check only README installation links and their targets. No edits.` | **Read only** · Broken paths, case mismatches or missing sections |
| **Upgrade impact · v1.9.0**<br>`What must change if we upgrade to this candidate? Preserve business requirements. Read only.` | **Read only** · Use [actual dependencies](../skills/swift-cycle/references/governance-boundaries.md#version-impact) to identify changes, what can stay, missing evidence and how to verify |
| **Fix and recheck**<br>`Fix only broken links in DESIGN.md. Recheck all other findings without editing them.` | **Writes** · [Verify current files](../skills/swift-cycle/references/governance-boundaries.md#bounded-alignment), repair only those links and list open issues |
| **Revisit findings**<br>`Review open findings against the original criteria. No edits.` | **Read only** · Resolved, still open or unverified, with evidence |

Asking to “align everything” gets a list of differences and their impact. Specify what may change. In a [test project](compatibility.md#m4-local-acceptance), the agent fixed only the approved link and reported a mismatched export header as unresolved.

</details>

<a id="requirements"></a>

### 📋 Requirements

<details>
<summary>Clarify scope and evaluate a change · 3 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Clarify a need**<br>`For bulk imports, list the decisions I need to make and example acceptance checks. No edits.` | **Read only** · Open decisions, boundaries and examples |
| **Assess a change**<br>`We also need deduplication. Only assess the impact on this milestone.` | **Read only** · Affected features, what depends on them and when to schedule the change |
| **Record requirements**<br>`Update the PRD with agreed deduplication rules and acceptance criteria. Leave scheduling open.` | **Writes** · Update the requirements and keep undecided options open |

</details>

<a id="design"></a>

### 📐 Design

<details>
<summary>Draw the system and record decisions · 4 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Map the architecture**<br>`Update DESIGN from the code. Show dependency directions in a UML component diagram.` | **Writes** · Update the overview and editable diagram |
| **Assess a refactor**<br>`Can both importers share a parser? Review only.` | **Read only** · Existing code, callers and regression risks |
| **Assess a redesign**<br>`What would moving the import queue into a service affect? Propose only.` | **Read only** · Responsibility changes, compatibility risks and behavior to preserve |
| **Record a decision**<br>`Use our ADR convention for the agreed queue choice. Link it from the SAD.` | **Writes** · Document alternatives, trade-offs and when to revisit the choice |

</details>

<a id="planning"></a>

### 🗺️ Project planning

<details>
<summary>Set direction and plan a milestone · 3 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Shape the blueprint**<br>`Update the blueprint with users and scenarios. Mark undecided ideas as tentative.` | **Writes** · Clarify product boundaries and keep proposals out of the schedule |
| **Plan milestones**<br>`Update the roadmap for the selected requirements. Include dependencies and exit criteria.` | **Writes** · Define outcomes, sequence and completion criteria |
| **Detail one milestone**<br>`Detail only this milestone. Order work packages by dependency, add checks and link the plan from TODO.` | **Writes** · Maintain one numbered plan and link the current package from TODO |

</details>

<a id="implementation"></a>

### 💻 Implementation

**[Delivery scope in 2.3](../skills/swift-cycle/references/development.md#scope)** · Confirm scope, acceptance criteria and write access first. For the same import project, send one of these requests.

- `$swift-cycle implement adaptive fix import parsing` stops after the work package passes.
- `$swift-cycle implement milestone finish the import stage` also requires a preview and a successful stage check.
- `$swift-cycle implement continuous complete the import and export goal` continues through export and a round-trip test.

You can omit `implement` before these three scope words. Planning alone starts no implementation. Use the current agent by default and delegate when authorized. Required independent tests need someone who did not implement the change to check the integrated version.

**Per-package checks** · To check each frozen package before delivery, add `开启逐包自动验收` and the applicable folders or package types to the root `AGENTS.md`. Existing [acceptance criteria](../skills/swift-cycle/references/development.md#cycle) apply with or without this setting. It grants no sign-off, record keeping or independent API access. Use `$swift-cycle accept current stage` to inspect existing evidence only.

<details>
<summary>Build, refactor or investigate a failure · 4 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Build a feature**<br>`Implement the agreed import checks. Add tests and usage notes. Leave it uncommitted.` | **Writes** · Code, test results and usage notes |
| **Refactor**<br>`Extract the agreed shared parser. Preserve both entry points and run regression tests.` | **Writes** · Share the logic and verify existing behavior and errors |
| **Fix a failure**<br>`Record this failed check and read it back. Find the cause, fix it and retest.` | **Writes** · Keep the initial failure, describe the fix and report retest results |
| **Work through a plan**<br>`Follow the current plan through milestone acceptance. Stop at permission boundaries.` | **Writes** · Implement and verify each package, reporting blockers and missing evidence |

</details>

<a id="documentation"></a>

### 📚 Documentation

<details>
<summary>Find gaps and update project documents · 6 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Review the docs**<br>`Review the docs for gaps, duplicates and outdated advice. No edits.` | **Read only** · What to reuse, what is missing and which source governs |
| **Migrate existing docs**<br>`Move only the docs in the agreed path list. Fix links and preserve the text.` | **Writes** · Update approved paths and incoming links, leaving business logic alone |
| **Improve onboarding**<br>`Edit only README. Show new users how to try each task and recognize success.` | **Writes** · Organize first use and common tasks around user goals |
| **After a change · v1.9.0**<br>`Check only whether new files appear in the design tree, reading guide and README navigation.` | **Read only** · Distinguish broken links from missing routes. [Specify the scope](../skills/swift-cycle/references/governance-boundaries.md#bounded-alignment) before repairs |
| **Update a manual**<br>`Update MANUAL from verified steps. Include troubleshooting and recovery conditions.` | **Writes** · Add success signals, error handling and recovery checks |
| **Review retirement**<br>`Check whether we can retire the old guide. List incoming links and replacements. No edits.` | **Read only** · Readers, replacement sources and material to preserve |

</details>

<a id="experience"></a>

### 🧠 Progress and lessons

<details>
<summary>Track problems and reuse lessons · 5 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Log only**<br>`Append this failure and its impact to TODO. Read it back and stop. No fix yet.` | **Writes** · Add one issue and leave earlier entries intact |
| **Defer an issue**<br>`Mark the issue as unscheduled in TODO. Record impact, when to revisit it and who can schedule it.` | **Writes** · Keep it open until resolved. The authorized planner assigns a milestone |
| **Update progress**<br>`Update only TODO. Put the next action first and keep unresolved issues.` | **Writes** · Show the current stage, remaining gap and next action |
| **Capture a lesson**<br>`Update DEVLOG with the finding, its cause and a check to reuse next time.` | **Writes** · Consolidate related lessons and keep their limits |
| **Reuse lessons**<br>`Review DEVLOG without editing. Which edge cases should we test when changing the importer?` | **Read only** · Relevant lessons and suggested checks |

A failed required check blocks milestone closure. Keep the issue and its acceptance conditions visible even when work is deferred.

</details>

<a id="delivery"></a>

### ✅ Acceptance and delivery

<details>
<summary>Check evidence and prepare a handoff · 4 prompts</summary>

| Task and prompt | Result and scope |
| :--- | :--- |
| **Check readiness**<br>`Review existing evidence without edits. Are the milestone exit criteria met?` | **Read only** · Met criteria, blockers and outstanding human checks |
| **Save a review snapshot**<br>`Save a dated review snapshot with the version, evidence and unverified items.` | **Writes** · Freeze the review as it stood without overwriting it later |
| **Close a milestone**<br>`Verify overall acceptance. If it passes, close the milestone and update the plan and progress.` | **Writes** · Close only on success and preserve open issues and next steps |
| **Prepare delivery**<br>`List proposed files, a summary and a commit message. No edits or staging.` | **Read only** · Separate this change from earlier edits and local materials |

</details>

<a id="automatic"></a>

### 🔄 Passive skills

Checks apply only to the current task. Read-only requests produce findings only. See the [overview](../README.md#automatic). Version 2.3 checks whether a rerun or upgrade could bring back obsolete content. The `cleanup` command gives advice without moving or deleting files.

<details>
<summary>18 triggers and their limits</summary>

| Trigger and action | Limits |
| :--- | :--- |
| **Starting work**<br>Read the relevant references, then [check both records](../skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff) separately | Edits, takeover and recovery require both records in full. Status queries use relevant evidence only |
| **Temporary files and recovery**<br>Check [root scratch space](../skills/swift-cycle/references/document-profiles.md#项目根临时目录) and Git ignores before edits | No creation on read-only tasks. Preserve conflicting paths and files still in use |
| **Binding and record protection**<br>Check [record origins](../skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检) during adoption or when records are missing | Keep existing rules. Recover history before creating authorized records that never existed |
| **Hidden assumptions**<br>Check assumptions shared by requirements, code and tests | Verify when needed and preserve requirements. See the [audio example](compatibility.md#m4-domain-acceptance) |
| **Reuse**<br>Inspect [existing code and callers](../skills/swift-cycle/references/document-profiles.md#代码组织与能力复用) before a feature or refactor | Use existing tests and required behavior to explain the design choice |
| **Visual explanations**<br>Show alternatives or an [interactive example](../skills/swift-cycle/references/zh-CN.md#界面与交互) for hands-on requests | Identify what is simulated and what is actually implemented |
| **Impact analysis**<br>Check [direct effects](../skills/swift-cycle/references/lifecycle-and-closeout.md#incremental-check) of a rename or change in behavior or use | Check incoming links for heading edits. Trace old callers and steps that could recreate retired content. Report issues outside scope |
| **Immediate verification**<br>Run the closest existing check after each small change | Separate missing tools, skipped checks, failures and gaps in coverage |
| **Issue tracking**<br>[Record and read back](../skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral) confirmed defects, agreed check failures and blockers | Only the designated writer logs them. Retest the original case and affected behavior after repairs |
| **Durable names**<br>Check that names of new long-lived modules and tests describe their purpose | Preserve historical migrations and fixed paths |
| **Startup checks**<br>Trace a changed launch path from the user entry to scripts and packaging | Verify callers, identity checks and rollback |
| **Completion checks**<br>Match [exit criteria](../skills/swift-cycle/references/lifecycle-and-closeout.md#完成判断) to the version and coverage | Missing required evidence blocks completion. Sign-off and release are separate decisions |
| **External reviews and tools · v1.9.0**<br>[Compare earlier findings](../skills/swift-cycle/references/governance-boundaries.md#version-impact) on an explicit external request | Read only by default. Flag missing baselines. The caller handles scheduling, storage and alerts |
| **Technical debt**<br>Inspect [patches and duplication](../skills/swift-cycle/references/lifecycle-and-closeout.md#里程碑验收与技术债) when closing a code milestone | Check dynamic registration and external callers before judging apparently unused code |
| **Documentation updates**<br>Follow current references when behavior or progress changes | Update only affected items within scope. Preserve snapshots |
| **Capturing lessons**<br>Record reusable decisions with their reasons and limits | Keep unverified ideas tentative and avoid duplicating the activity log |
| **Continuing work**<br>Check the agreed [delivery scope](../skills/swift-cycle/references/development.md#scope) | Stop when it is met. Return nested results to the parent. Pause affected work if permissions or recovery conditions change |
| **Instructions and records**<br>Revisit standing rules and one-off reviews when plans change | Keep exceptions, open issues, initial failures and recovery conditions. Retiring a procedure does not authorize deleting its records |

</details>

<a id="handoff"></a>

### 🔄 Move to a new chat

Confirm that the loaded Swift Cycle includes the [handoff instructions](../skills/swift-cycle/references/lifecycle-and-closeout.md#handoff). In a saved local project, send this line by itself without backticks.

```text
$swift-cycle handoff
```

You can also select Swift Cycle from the skill menu and type one space followed by `handoff`. Send nothing else. If the host records a link, both chats must verify its target against the original host’s trusted skill entry. If verification fails, keep the original chat and check dispatch history before doing anything else. [Version limits](compatibility.md#handoff-menu)

This authorizes one successor in the same project and directory, retaining the title by default. After verifying the source and receiving the handoff, the successor archives only the source chat, keeping its history. It then resumes from project records within existing permissions. For a status check, use [read-only pickup](#project-setup).

**In 2.3** — In a multi-root project, start from the primary directory. Both chats check the host, project ID, primary directory and all roots against the original dispatch. Reordering roots is fine. Missing evidence or a changed directory stops the transfer. Attached folders grant no extra permissions.

If the host lacks the required tools, use the sanitized handoff note manually. If dispatch is uncertain, keep the source and reconcile the first receipt without resending. If the archive result is unclear, check the original request and the exact source ID in the host’s archive list before continuing. Do not archive again. An explicit denial stops the handoff even if the archive list changes later. Forwarded messages, quotes, extra arguments and other commands do not trigger a transfer.

<a id="github-collaboration"></a>

### 🔗 GitHub collaboration

Work stays local by default. [GitHub collaboration](../skills/swift-cycle/references/lifecycle-and-closeout.md#github-collaboration) is optional. Include an issue link for this repository with the second example.

> Check the delivery against our local plan. List anything missing. Don’t connect to GitHub or change any files.

You get a read-only comparison. No Git repository or GitHub account is required.

> Use the linked issue for scope and acceptance. Fix the problem, check the result, commit, push the branch and open a draft PR. Leave the issue open. Don’t request review or merge.

The PR links back to the issue and reports what passed and what remains unverified. If the plan already defines the task, link to it instead of opening a duplicate issue. For follow-up fixes, check the latest commit on the same PR. A milestone groups work. Check the project’s exit criteria separately.

<a id="lint"></a>

### 🧪 Skill Lint and regression tests

Maintaining this repository? From its root, follow the [setup instructions](../tools/README.md) and run the structural check. Projects using the skill keep their own checks.

```console
python -I -B -X utf8 tools/check_repository.py
```

This checks links, templates, bilingual navigation and Git policy. Add `--quick-validator` with the path to the official `quick_validate.py` for package format checks. Run [regression tests](../tests/) separately. Neither check proves actual agent behavior.

<a id="preview"></a>

### 🖼️ Sample output

**The tests passed. Can we close the stage?** An archiving tool that checks dates reported `Project acceptance OK` on its last run. Here are translated excerpts from the answer from the v1.8.0 skill package to the [opening question](#first-task) in a [read-only handoff test](compatibility.md#m5-handoff-example).

> **M2/W1 isn't ready to close.**
>
> The tests only cover years where both rules agree, so even a passing run would miss this defect.

The tests missed 2100. The logic in `model.py` gives February 29 days that year, but the Gregorian calendar gives it 28. The agent traced the code without running the program or editing any files.

## 🧰 Prerequisites

- Open the project in a tool that supports Agent Skills. You can start a read-only review with the code and docs you already have.
- For installation with GitHub CLI, run `gh skill install --help` to check that your GitHub CLI supports [skill installation](https://cli.github.com/manual/gh_skill_install). Version 2.3 has no Python or third-party npm runtime dependencies. Use Node.js 24 LTS or a compatible version for the [independent API](#api-commands), [evidence checks](../skills/swift-cycle/references/verification.md) or for the Windows fallback when a known local project is missing from the host list. The fallback reads only the existing registration. Missing built-in SQLite support or an unverified project blocks chat creation.

<a id="quick-start"></a>
<a id="codex"></a>
<a id="claude-code"></a>
<a id="github-copilot"></a>

## 🚀 Install or connect

**Choose one install method.** If you already have a copy, follow [update and rollback](compatibility.md#codex-installation-and-rollback) first. Back up the old copy and verify a clean replacement before switching.

**One Codex project** · Run this in the project root to copy the skill from the default branch. The `npx` installer requires Node.js and npm.

```sh
npx skills add Solismuchengxue/skill_swift_cycle --skill swift-cycle --agent codex --copy
```

**Pin v2.3.0 for your Codex user account** · Run this in PowerShell 7 on Windows.

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v2.3.0
```

Check for all 28 files in `.agents/skills/swift-cycle/` at the chosen scope. For GitHub CLI, also check `gh skill list`. In a new chat, [select the skill](https://learn.chatgpt.com/docs/build-skills) and send `$swift-cycle help` before the read-only example below.

[Check installation evidence and limits](compatibility.md#status). Keep just one active copy.

<details>
<summary>📦 Project-only installs, other tools and manual setup</summary>

- **Codex for one project** · From the project root, replace `--dir` and its path in the command above with `--agent codex --scope project`.
- **[Claude Code](https://code.claude.com/docs/en/skills)** · After installation, use `/swift-cycle` in chat.

```shell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --agent claude-code --scope user --pin v2.3.0
```

- **[GitHub Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)** · Use `/swift-cycle` in the CLI.

```shell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --agent github-copilot --scope user --pin v2.3.0
```

- **Manual setup** · Choose a specific version and copy the complete `skills/swift-cycle/` directory following the [manual instructions](compatibility.md#manual-installation). When maintaining this repository, use its source as described in [AGENTS.md](../AGENTS.md#swift-cycle).

</details>

<a id="first-use"></a>
<a id="example-delivery-loops"></a>

## 🎬 Try it on an existing project

1. Locate the goal for the current stage and the latest test report. Use your project's existing progress tracker.
2. Select the skill and send the [read-only handoff prompt](#first-task). You can try it without initializing the project or adopting the skill.
3. Compare the answer with the [sample output](#preview). Look for a decision, references to the evidence and any remaining checks. A past report alone leaves the current version unverified.

To explore the risk, ask “Which example best illustrates the problem? Keep this read-only.” Give a separate scope for running checks or making repairs.

<a id="help"></a>
<a id="repository-layout"></a>

## 🛠️ Everyday use and help

### ❓ Common questions

**Why did the handoff stop when I switched machines or worktrees?**

Git may have left local history behind. At handoff or before editing, the agent [checks progress and maintenance notes](../skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff) in a separate step. Only then does it read code or diffs. Recover missing history from an approved source. An empty replacement would lose it.

**Will every project get a full set of templates?**

No. Swift Cycle [chooses documents by purpose](../skills/swift-cycle/references/document-profiles.md#文档职责与按需选择) and reuses existing equivalents. BLUEPRINT describes the product direction. PRD records agreed behavior and acceptance criteria.

To tidy up your progress notes, try “Update only TODO. Put the next action first and keep open issues and deferred work.”

<details>
<summary>📚 Browse ten core templates and two optional outlines</summary>

- **Project root** · [AGENTS](../skills/swift-cycle/templates/AGENTS.md) · [DESIGN](../skills/swift-cycle/templates/DESIGN.md) · [DEVLOG](../skills/swift-cycle/templates/DEVLOG.md) · [README](../skills/swift-cycle/templates/README.md) · [TODO](../skills/swift-cycle/templates/TODO.md)
- **docs/** · [BLUEPRINT](../skills/swift-cycle/templates/docs/BLUEPRINT.md) · [MANUAL](../skills/swift-cycle/templates/docs/MANUAL.md) · [PRD](../skills/swift-cycle/templates/docs/PRD.md) · [ROADMAP](../skills/swift-cycle/templates/docs/ROADMAP.md) · [SAD](../skills/swift-cycle/templates/docs/SAD.md)
- **By decision or milestone** · [Architecture decision](../skills/swift-cycle/templates/docs/adr/ADR-NNN.md) · [Milestone plan](../skills/swift-cycle/templates/docs/milestones/M1_PLAN.md)

The [revised templates](compatibility.md#template-examples-2026-12-15) are included in v1.8.0. Text in double braces is a writing prompt. Rewrite it in your own words or replace a single-row table with a sentence.

</details>

A new or fully rewritten DESIGN needs a UML structure diagram. [New architecture diagrams](../skills/swift-cycle/references/zh-CN.md#工程图) default to editable SVG. Keep existing Figma originals and prefer Mermaid for flows and sequences.

**What happens if a check fails?**

With write access, the agent [records confirmed problems](../skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral) and reads the entry back before fixing and retesting. A failed required check blocks milestone completion. Deferred issues stay in TODO with their impact and the conditions for revisiting them.

For help, open a [GitHub issue](https://github.com/Solismuchengxue/skill_swift_cycle/issues) with your tool, skill version, steps to reproduce and sanitized error details.

<a id="roadmap"></a>

### 🗺️ Development roadmap

| Question | Where to check |
| --- | --- |
| What do the install commands provide? | [2.3](compatibility.md#status) includes 18 active commands for handoff, delivery, review and more. The independent API starts off. Check which package your session loaded. |
| Can I hand off a chat? | [M11](milestones/M11_PLAN.md) was tested with plain text on [one machine](compatibility.md#sc11-03). For the skill menu, check the [M14 installation and test results](compatibility.md#handoff-menu). Confirm the loaded copy includes the [command](#handoff). v1.9.0 lacks it. |
| When does work resume or stop? | [M12](milestones/M12_PLAN.md) tested working to a stop condition in one turn and retrying only a blocked check after user intervention. Automatic wake-up across turns remains unverified. |
| Do I need GitHub? | Local work remains the default. [M13](milestones/M13_PLAN.md) added [optional collaboration](#github-collaboration) to the source tree. v1.9.0 lacks this guidance. |
| What is still under evaluation? | We tested [both handoff methods](compatibility.md#handoff-menu) on one machine. We have yet to measure how the [M14 changes](milestones/M14_PLAN.md#current-candidates) affect maintenance work in real projects. Check which version your project loads. |
| How much does a status check read? | The [M15 repository pilot](milestones/M15_PLAN.md) checks current notes and direct evidence. Editing, taking over or resuming work requires a separate full read of both records. Within a work package, reuse a complete check only if you can verify nothing relevant changed. Always read back writes. See [what the pilot measured](milestones/M15_PLAN.md#w9-second). |
| Why check again when a report says the test passed? | The [M15 source version](milestones/M15_PLAN.md#usage-candidates) checks for constraints hidden by truncated output and reconciles old tasks with current evidence. If a test passed locally but the recipient lacks the script, verification by the recipient remains open. |
| Do I verify the whole package every time? | The installer verifies installs and updates. For routine work, check the [bound source](../skills/swift-cycle/references/adoption-and-routing.md#agents-持久绑定合同). Reread the entry in a new chat or work package, when moving from review to edits, on takeover or recovery, and after updates. A tool must return every line to the model even on a cache hit. Reuse a complete read only within the same work package after verifying it is still current. Stop on a pin mismatch or source conflict. |
| How do I report a cancelled check? | Start the [progress note](../skills/swift-cycle/templates/TODO.md) with the result, what remains unverified and the next step. For example, “G shipped. The test on another machine was cancelled, so that environment remains unverified. Next, check the exported file.” Keep earlier evidence in place. |

[Full roadmap](ROADMAP.md) · [Progress](../TODO.md) · [Skill instructions](../skills/swift-cycle/SKILL.md) · [Engineering standard](engineering_standard.md)

**[v1.9.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.9.0) · [Upgrade reviews](milestones/M8_PLAN.md) and [external follow-up](milestones/M9_PLAN.md)**

Start with upgrade impact under [project health](#health). Once the scope is clear, try “Fix only the gap we confirmed in the DESIGN.md reading guide, run existing checks and reassess.”

An external timer ran the [repository checker](../tools/README.md) during the trial. A maintainer logged and fixed the issue. The timer has ended. Automatic skill loading and notification delivery were not tested.

<details>
<summary>Earlier releases and repository checks</summary>

**[v1.8.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.8.0) · Project health**<br>
[M4](milestones/M4_PLAN.md) adds read-only project reviews, incremental checks during edits and repairs limited to the scope you approve. See the [test cases](milestones/M4_PLAN.md#w1-验收基线) and [cross-domain results](compatibility.md#m4-domain-acceptance).

**Repository checks and skill validation · v1.8.0**<br>
For [M5](milestones/M5_PLAN.md) we reviewed [three versions](compatibility.md#m5-w1-baselines), tested [GPT‑6.3 Astra on its own](compatibility.md#m5-native-scope) and [compared five setups](compatibility.md#m5-rule-comparison). We [kept the full skill](compatibility.md#m5-rule-decisions). The v1.8.0 package passed all 96 scenarios twice in [local testing](compatibility.md#m5-evidence-review). The [repository tools](../tools/README.md) compare open tasks, build an evidence note from a run receipt and check the outline of a new Chinese TODO. The [pre-write checks](compatibility.md#m5-prewrite) run only when the editing tool calls them. They are separate from the installed skill. [Decide whether to upgrade](milestones/M5_PLAN.md#w6).

**[v1.7.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.7.0) · Earlier milestones**<br>
[M1 architecture diagrams](milestones/M1_PLAN.md), [M2 handoffs and permissions](milestones/M2_PLAN.md) and [M3 lighter daily maintenance](milestones/M3_PLAN.md). See the [pre-release checks](compatibility.md#candidate-record-recheck).

**Repository trials**<br>
[M6](milestones/M6_PLAN.md) evaluates [actual version impact](../tools/README.md#project-version-impact); try the [reusable local link check](../tools/README.md#project-link-check). [M7](milestones/M7_PLAN.md) tests explicit one-shot, read-only checks across isolated project types. These trials neither schedule checks nor ship with the skill.

**Completed · [M10 engineering quality automation](milestones/M10_PLAN.md)**<br>
[PR #2](https://github.com/Solismuchengxue/skill_swift_cycle/pull/2) separated the validation tools in `tools/` from regression tests in `tests/`. [Skill Lint](#lint) runs locally. Use each project's own checks. The PR workflow runs repository checks and regressions. Run the official format validator locally.

</details>

<a id="compatibility-and-boundaries"></a>
<a id="license"></a>

## 📄 Limits and license

- Swift Cycle works on one authorized project. Adoption grants no permission to commit, push, publish, deploy, install, incur charges, access credentials or delete files. Temporary work goes in root `tmp/`. Check ownership and permissions before cleanup.
- [Both Windows machines loaded v2.2.0](compatibility.md#codex-user-installation-verification-v2-2-0) by explicit selection after the backup and update checks. Desktop menu selection and installation in Claude Code or Copilot CLI remain unverified. See [compatibility and evidence](compatibility.md#status).
- [MIT License](../LICENSE)
