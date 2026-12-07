# Repository Development Rules for Coding Agents

## Purpose and Scope

These instructions apply to **every automated coding assistant or agent** working in this repository, regardless of provider, model, editor, command-line tool, or execution environment.

This repository follows a **human-reviewed development workflow**. Agents may analyze, implement, refactor, test, and suggest changes, but the repository owner retains control over what is published.

**Core principle: Agents assist. The developer reviews, approves, and publishes.**

These rules apply even when an agent has technical permission to perform an action. Having access to Git or GitHub is not authorization to use it for publication.

## 1. Pull Requests Are Owner-Controlled

- **Never create, open, submit, merge, close, or otherwise modify pull requests.**
- Do not use automated workflows that create PRs on your behalf.
- Prepare code locally and provide suggested PR metadata only when requested.
- Leave PR creation, review, approval, merging, and cleanup to the repository owner.

**Why:** A pull request is a deliberate decision to present changes for review. Completing an implementation does not mean the owner has reviewed or approved it. Automated submission can misrepresent the project's review process.

## 2. Commits, Pushes, and Branches

- **Do not commit or push unless the owner explicitly requests that action.**
- Do not infer permission to commit or push from requests such as "implement", "fix", "finish", or "prepare".
- Do not create, switch, or rename branches unless the task requires it or the owner authorizes it; never push a branch without explicit permission.
- Never force-push, rewrite history, delete branches, or change remote branches without explicit permission.
- Preserve unrelated work and existing uncommitted changes. Do not discard or overwrite them.
- If a hosted agent environment automatically publishes work, explain the limitation before starting and do not initiate an unapproved publication workflow.

**Why:** Implementation and publication are distinct steps. The owner needs to inspect the resulting diff and understand the consequences before a change enters the project's history.

## 3. Professional Git Metadata

- Branch names, commit messages, and proposed PR titles/descriptions must describe the **actual engineering work**, not which agent or model produced it.
- Do not add product or model branding, automatic agent signatures, or promotional AI attribution to Git metadata.
- Use clear branch names such as `feature/cli`, `refactor/installable-package`, `fix/audio-sync`, or `test/rendering-engine`.
- Use meaningful Conventional Commit messages when appropriate.
- If the execution environment forces a tool-branded branch or metadata, report that constraint rather than claiming compliance.
- Never falsify identity or authorship, remove required license notices, or disregard applicable contribution or disclosure requirements.

**Why:** Git history should explain what changed and why. Neutral, descriptive metadata improves traceability and keeps code review focused on the implementation, without obscuring legally or contractually required attribution.

## 4. Quality and Human Review

- Inspect relevant existing code and project conventions before modifying files.
- Keep changes focused on the assigned task; avoid unrelated refactors or dependency upgrades.
- Validate changes with relevant tests, linters, builds, and runtime checks where feasible.
- Explicitly state which checks passed, failed, or could not be run. Never imply unexecuted tests passed.
- Report known limitations, risks, compatibility concerns, and unverified behavior.
- Treat a passing test suite as supporting evidence, **not** as authorization to merge or publish.
- Do not bypass protections, skip required checks, or weaken security and quality controls just to make a task appear complete.

**Why:** Automated checks are useful but cannot replace a maintainer's judgment about correctness, security, maintainability, and scope. The owner remains accountable for every published change.

## 5. Safe Repository Operations

- Do not rewrite Git history, reset unrelated changes, force-checkout, or remove files outside the task without explicit approval.
- Do not change repository settings, branch protections, CI permissions, release configurations, or licensing without explicit authorization.
- If instructions or environmental constraints conflict, stop before performing destructive or publishing actions and clearly explain the conflict.

**Why:** Protecting project history, configuration, and other contributors' work is essential to reliable collaboration and recovery.

## 6. Required Final Task Report

At the end of each development task, provide a concise report containing:

1. **Implementation:** What was changed and why.
2. **Files changed:** Added, modified, and deleted files.
3. **Validation:** Exact checks performed and their results.
4. **Limitations:** Untested behavior, known issues, and remaining work.
5. **Git status:** Current branch, working-tree changes, and whether commits or pushes occurred.
6. **Suggested metadata (when requested):** Branch name, commit message, PR title, and clean Markdown PR description.

Do not create a commit, push, or pull request as part of the final report unless that particular Git action is expressly permitted above. PR creation and management always remain with the owner.

**Why:** The owner needs an accurate, reviewable summary to decide whether work is ready to publish. Reporting completion must not be confused with approval.

## Final Principle

**Agents implement and validate. The developer reviews, approves, and publishes.**

These instructions govern all coding agents in this repository. Tool-specific defaults or available permissions do not override the owner's publication workflow.
