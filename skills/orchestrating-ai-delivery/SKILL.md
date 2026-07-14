---
name: orchestrating-ai-delivery
description: Use when a user wants to run a software or product project through multiple Codex tasks, AI roles, virtual-team windows, document handoffs, automated stage routing, or a reusable delivery workflow while controlling token cost and coordination overhead.
---

# Orchestrating AI Delivery

Deploy the smallest AI delivery team that preserves the project's real quality and independence needs. Roles are responsibilities, not automatically permanent threads.

## Workflow

1. Inspect the project, current artifacts, risk, duration, and user approval needs.
2. Select `lean`, `standard`, or `strict`. Default to `lean`; load `references/operating-modes.md` when the choice or routing is unclear.
3. Present the topology, expected gates, and token-cost tradeoff. Creating user-owned Codex threads requires explicit user authorization. Planning a topology is not authorization.
4. Initialize project state with:

   `python scripts/init_team.py --project-root <path> --project-name <name> --mode <mode>`

5. If authorized, create only the selected threads. Record thread IDs in `.ai-team/threads.md`. Give each thread one responsibility, exact inputs, expected artifact, stop condition, and return route.
   If thread tools are unavailable, generate the same named role prompts and a manual handoff sequence instead of pretending automation occurred.
6. Dispatch one active stage at a time unless tasks are genuinely independent. Update `.ai-team/status.md` with `planned`, `dispatched`, `running`, `completed`, or `blocked`.
7. Treat dispatch and thread activity as different facts. Verify thread activity and the expected artifact before waiting. Do not wait for an automatic report when no thread is active; re-dispatch or report the stalled state.
8. At a gate, verify the artifact and fresh evidence, then route forward, return for correction, or ask the user only for a reserved approval.

## Context and Token Rules

- Route only required documents. Historical projects go first to the role auditing them; downstream roles read the approved synthesis.
- Use one shared status file and short delta handoffs. Do not generate a report merely to restate status.
- Keep role charters stable; store business rules, thresholds, models, and architecture in project documents.
- Run independent verification at risk-based milestones, not after every status change.
- If coordination cost, repeated context loading, or token use becomes disproportionate, collapse roles and switch to a leaner mode while retaining the next meaningful independent gate.
- Never treat tests, development claims, review, or business acceptance as interchangeable evidence.

## Approval Boundary

Reserve user approval for scope, budget, business rules, high-risk model principles, irreversible external actions, and final acceptance. Routine routing belongs to the controller. If the user asks only to discuss or design the workflow, do not create threads or project files.

Use templates under `assets/templates/` through the initializer. Keep project-specific knowledge out of this skill.
