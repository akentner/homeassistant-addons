---
created: 2026-12-05T00:00:00.000Z
title: coding-assistants - Renovate PRs weekly and grouped (decided, not implemented yet)
area: coding-assistants
severity: minor
files:
  - .github/renovate.json (customManagers for openai/codex, hc, hc-tui, tool pins in coding-assistants/)
---

## Idea

Renovate opens a PR for every new version of the pinned tools in `coding-assistants/` (Codex, hc, hc-tui, shell
tools). With runtime updates (`tool-update`, PR #159) the image pins are only seeds, so the PR flood is no longer
needed at that rate.

## Decision (user, 2026-12-05)

- Record the idea: run Renovate for the `coding-assistants` tool pins **weekly** and **grouped** (one PR per week with
  all tool bumps instead of one PR per tool and release).
- **Do not implement yet.** First see how the runtime updates (`tool-update`) feel in live use.

## Sketch for later

- `packageRules` for the `coding-assistants/` pins (Codex, hc, hc-tui, fff, eza, delta, difftastic, yazi, atuin, tealdeer,
  lazygit, yq, ttyd, ha CLI): `groupName`, `schedule: ["before 6am on monday"]`, `groupSlug`.
- Keep security updates out of the schedule (`vulnerabilityAlerts` stay immediate).
- The CI workflow `refresh-pins` must keep working on the grouped branch (it updates the SHA256 pins after a Renovate
  PR; check that a multi-tool bump refreshes all pins).
- Seeds only matter for a fresh container: with a runtime update on `/data` a stale seed never wins.

## Open

- Decide after live use: weekly or longer, which tools stay immediate (e.g. Codex), whether the seed needs bumping at
  all between add-on releases.
