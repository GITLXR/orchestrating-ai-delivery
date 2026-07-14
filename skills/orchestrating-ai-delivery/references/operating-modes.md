# Operating modes

## Selection

Choose the smallest mode that preserves a required independent decision boundary.

| Mode | Persistent topology | Use when |
|---|---|---|
| `lean` | Main delivery; independent verification; business acceptance on demand | MVPs, prototypes, small or medium single-team projects |
| `standard` | Controller; business/product; technical delivery; verification/acceptance | Several subsystems, meaningful business ambiguity, or multi-stage delivery |
| `strict` | Controller plus separately accountable business, product, technical, development, testing, acceptance, and required specialists | Regulated, high-loss, long-running, multi-team, or audit-heavy work |

Do not choose `standard` or `strict` only because role names exist. Record the reason for each persistent thread.

## Routing

- System-wide role, communication, and approval changes go to the governance controller.
- Project scope, priority, constraints, and formal changes go to the project controller.
- Specialist discussion may happen directly, but formal changes return through the project controller.
- Reference projects are evidence, not specifications. Route them to the auditing role; route the approved synthesis downstream.
- A specialist owns the method of a model. The approved business objective and versioned model document own its current rules, weights, and thresholds.

## Gates

`lean`: one independent verification gate before release and business acceptance when the product is usable.

`standard`: business approval, product/technical readiness, milestone verification, business acceptance.

`strict`: add independent specialist and compliance gates only where failure impact justifies them.

After two repeated fix/review cycles, inspect whether the task boundary, tests, or architecture is wrong before authorizing another cycle.

## Token guard

At each milestone, check for repeated document loading, duplicated reports, inactive threads, and role work that can be sequential in one context. Downgrade the mode when coordination costs more than the independence it buys.
