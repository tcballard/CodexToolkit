---
name: feature-map
description: "Use to document or refresh how to reach application features, reproduce screenshot reports, connect interactions to source and detect stale feature paths. For navigable product maps, not architecture inventories."
---

# Feature Map

Read existing maps and local instructions. Identify version, roles, form factors and the safe test environment. Prefer a clean profile with synthetic data. For a screenshot, first match distinctive visible controls to candidate views, keeping alternatives until a route is reproduced.

1. Enumerate entry points from menus, shortcuts, routes, component registrations and feature flags. Include permission-dependent and narrow-screen variants. Record inaccessible areas. Do not bypass grants.
2. For each journey, start from a named reset state. Record exact labels or accessible selectors, shortcuts, state transitions and the observable outcome. Link to a stable source path and symbol and a regression test where available. Check cancellation and recovery without destructive actions.
3. Replay from the reset state. Capture sanitised evidence if requested. Record observed, simulated, source-only, planned or blocked and the environment. A screenshot alone does not establish navigation.
4. Refresh affected rows when routes, flags or selectors change. Keep user-authored annotations and IDs. Inspect moved files before declaring removal. Check every referenced path and rerun changed journeys, marking unverified ones stale.

## Deliver

Write `FEATURE_MAP.md` when authorised, otherwise return a proposed patch. Include a searchable index by visible symptom and the last checked revision. Use one record per journey, for example:

    F07 | Waiting job details | Test profile, read-only grant
    Mission → Waiting → expand job | shows sequence, no action buttons
    Close → returns to same list | source path#symbol | check and evidence
    Verified on simulated tablet at revision … | hardware pending

List uncovered entry points and reproduction failures. For future refreshes give the exact local command or manual route and the files whose changes should trigger it. Do not enable background jobs.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `feature-map`. Count stale or blocked mapped journeys needing a fresh check. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.
