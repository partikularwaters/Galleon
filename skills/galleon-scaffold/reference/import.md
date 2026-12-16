# Applying an accepted mapping

One job: apply the accepted mapping with verified preservation. This is part of galleon-scaffold's work.

## Preconditions

Work requires the exact project root, the accepted mapping and its acceptance identity, and the preserved dirty baseline. It also requires content and ownership units, affected references, exact preimages and intended writes, the collision policy, the evidence home, and recovery and check requirements.

A missing or unaccepted mapping stops the work and returns to the user.

## Recheck

Recheck the accepted bytes, the baseline, and the intended dirty content. Every source unit carries a target and owner assertion. References include updated document-relative links and anchors. Ambiguous semantics or ownership stops before writing.

## Apply

Apply only the accepted mapping. Use the project's supported apply command or mechanism where one exists. Where none exists, say so plainly: shell writes are not guarded application evidence. Invent no destination and no new ownership.

## Preserve

Retire sources only after preservation checks pass. Do not relocate application code to fit the proposed shape. Do not change behavior. Stop on failed preservation, collision, stale input, or unknown state.

## Interruption

After an interruption, inspect the journal. Where none exists, state the mechanism left behind. Resume or roll back only recognized, supported states. Conflicting edits stop both paths. Unrestricted shell cleanup is never recovery evidence.

## Verify and hand off

Verify actual paths, digests, ownership, and reference assertions at their declared homes. Hand the evidence to galleon-audit and the user for acceptance. This procedure accepts nothing itself.

## Exclusions

Redesign, behavior changes, invented ownership, self-acceptance, and unrelated rollback.
