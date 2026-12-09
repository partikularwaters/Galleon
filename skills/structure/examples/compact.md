# Compact memory — Lantern Timer

A small local timer has one bounded active change and one maintainer; separate maintenance owners have not emerged. Choose `memory/CONTEXT.md` and `memory/state.md`, retaining timer code at `src/timer.py`. Alternative: separate state owners when different readers actually need them.

## Filled memory/CONTEXT.md

Capture: read root authority/router, `work/quiet-mode/plan.md`, `work/quiet-mode/evidence.md` and current Git state. Write only the progress, continuity and durable-choice sections of `memory/state.md`; code evidence stays with the change. Do not duplicate accepted decisions from `work/quiet-mode/acceptances.md`; reference identity/digest. Restoration: read this entry then state, verify referenced accepted plan/result and dirty inventory. Check current bytes against `work/quiet-mode/result.json`; matching HEAD is insufficient. Missing/changed dependencies stop confident continuation.

## Filled memory/state.md

Progress: quiet-mode implementation and three local timing checks passed; result awaits human acceptance at `work/quiet-mode/acceptances.md`. No status advancement inferred from tests.

Continuity: active work Q-1, exact checkout `/projects/lantern`; input plan QP-1 accepted in the example's fictional decision A-1. Remaining issue: owner must review whether muted alert is visibly clear. Next action: review result/evidence; do not begin a dependent change. `work/quiet-mode/result.json` owns actual path digests and command output.

Durable choices: use monotonic time for elapsed intervals, as selected by the fictional plan A-1; rationale stays with the plan. No real acceptance is asserted by this illustration.

These filled records are original illustrative designs, not live project blanks or tested readiness evidence. Project working files require acceptance of their specific design. Capture checks Git/status and changed bytes, writes only declared state/evidence owners, preserves acceptance history and secrets exclusion, and records unresolved work/next action. Restoration is project-owned/read-only: check history/status and result digests before trusting the note, recover current work, accepted decisions, issues and next action; stop on consequential drift. The record step never performs restoration or structure application. Fresh owner-started plain-resume and separate planted-drift observations are required for readiness; these examples do not provide them.
