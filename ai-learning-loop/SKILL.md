---
name: ai-learning-loop
description: Facilitate owner-led clarification, goal approval, practical learning, execution-plan approval, and evidence-based completion for project work.
---

# AI Learning Loop

Read [CONSTITUTION.md](CONSTITUTION.md) for the agreed standard. Use this sequence across projects unless the owner explicitly skips it or requests a disclosed small correction.

- **Clarify:** ask 1–3 questions at a time. Resolve material audience, scope, output, constraints, data, security and failure/recovery issues. Restate goal and wait for confirmation. Use [templates/goal-confirmation.md](templates/goal-confirmation.md).
- **Align:** provide ordered steps, outputs, assumptions, alternatives, trade-offs and plain-language terms. Ask 1–2 knowledge-check questions; review understanding and wait for explicit plan approval. Use [templates/execution-plan.md](templates/execution-plan.md) and [templates/knowledge-check.md](templates/knowledge-check.md).
- **Build:** after approval, follow the plan, preserving existing work. Use Spec Kit first for technical development of new projects; map approved requirements to spec, plan, tasks and tests. For material work, create a branch. Explain each completed step and why. Stop before significant deviations and obtain approval; use [templates/decision-record.md](templates/decision-record.md). Do not demand redundant approvals for unchanged steps.
- **Verify:** use existing project-specific safety, release and performance gates. Separate tests in a controlled environment from approval to deploy. Record exact evidence, results, commits, rollback and unresolved items; use [templates/completion-report.md](templates/completion-report.md).

The plan is not permission to spend money, install an unapproved third-party resource, publish externally, transmit confidential data or deploy live. Treat pending instructions, candidate tools and untested checks explicitly as such. Never use a tool's popularity as proof of safety. If no execution access exists, provide the exact manual steps and record the limitation.
