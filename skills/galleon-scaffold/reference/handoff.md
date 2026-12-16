# Conditional worker handoff

galleon-scaffold issues a worker handoff only when the work warrants a worker. It issues it after the plan approval gate. No worker by default.

## Packet

The packet uses the project's own terms for files, records, and identifiers. It carries:

- Stable item identity, accepted plan identity, and revision.
- The goal, exact inputs, and their owners.
- The dirty baseline.
- Allowed write paths and protected paths.
- Ordered steps and done checks per item.
- Stop and recovery rules.
- The evidence home and the next human gate.

## Precedent

The item names the exact accepted precedent artifact it follows, where one exists. A similar unreviewed draft is not a precedent. Redesign stays out of scope unless the accepted plan says so.

## Dependency stop

A batch stops before a dependent item when a required input or acceptance is missing. Completed earlier items do not authorize the missing one.

## Return

The worker returns completed work, exact remaining state, checks run, and evidence saved. Scaffold verifies the return. The worker does not accept its own result. Choosing models, launching queues, and closing tickets stay outside the handoff.
