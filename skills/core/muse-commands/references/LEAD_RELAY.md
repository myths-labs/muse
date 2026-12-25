# Lead relay

A lead is the session accountable for finishing the work. A Lane records its
role and goal. A project can keep one lead even if it has several old Lanes.
Shared files carry progress across conversations, accounts and clients. Each
client must have access to the same project and its own authorized runtime.

## Operator path

Send `/handoff save` in the old conversation. Read the result before switching.
Open the same project and send `/handoff 总管` to continue. Use `/handoff status`
to review without taking ownership. The assistant resolves the following
details. The operator never needs to type a Lane id or fill out a form once a
lead is pinned.

## Assistant path

Run the installed `muse-doctor.sh` helper with the selected interpreter, following
the shared handoff workflow. With a reviewed daily-v1 Lane, the sequence is

```sh
bash .agent/skills/muse-commands/scripts/muse-doctor.sh lead-status --workspace "$workspace"
# After normal save and readback of the canonical checkpoint
bash .agent/skills/muse-commands/scripts/muse-doctor.sh lead-pin \
  --workspace "$workspace" --command "$locked_resume" \
  --expected-pointer "$pointer" --expected-sha256 "$checkpoint_sha"
bash .agent/skills/muse-commands/scripts/muse-doctor.sh lead-status --workspace "$workspace"
```

The workspace is an absolute project path. Use the Lane's exact saved workspace
when pinning. Keep arguments separate, never evaluate a value from a checkpoint
as a shell command. The pointer goes in the current subject project's
`.muse/lead-relay.json`, with a project-relative workspace, canonical resume
target, version and checkpoint digest. The installer ignores it and its lock in
Git. Keep both local. A pointer contains no token, transcript or writer identity.
It is a navigation aid. The daily checkpoint is the source of truth.

| Result | Meaning |
|---|---|
| `NO_RELAY` | No pointer. Inspect the current project and locked Lane. Never pick by newest timestamp. Use `absent` as the initial pointer version. |
| `PINNED` or `UNCHANGED` | Reread the pointer and compare the intended role, Lane, workspace and digest before announcing the handoff. |
| `REVIEW_REQUIRED` | The pointer matches the current checkpoint. Review required reads, sources, worktree, access, pending jobs and current intent. |
| `STALE_RELAY` | Checkpoint changed, including after a writer claim. Reconcile the current record. Do not restore the older one. |
| `RELAY_CHANGED` or `STALE_VERSION` | Reinspect both pointer and checkpoint. Never overwrite a concurrent transfer. |
| `OTHER_LEAD_REVIEW_REQUIRED` | Keep the current lead unless a change has been explicitly authorized. Only then use `--change-lead` with the reviewed pointer version. |

On resume use the normal [daily workflow](DAILY_V1.md) and the native receiving
identity. Verify the prepared packet against the observed digest. Do not change
files between preparation and claim. Read back a successful claim, then refresh
the pointer with the new checkpoint digest. A former writer cannot repin the
Lane. A repeated resume by the same writer should not replay work. If a save
succeeds but pinning fails, the saved record is still canonical. Recover by
reviewing that record and retrying just the pointer step.

Legacy installations follow their own [onboarding](ONBOARDING_V1.md) rules.
Preserve any explicit closed status, scope and source gaps. Never mint a writer
or silently convert a legacy Lane for a handoff.

## Verification

The portable tests exercise real installer and state commands with synthetic
session identities. They check stale writers, conflicting saves, untrusted paths,
repeated claims and a return trip between providers. They do not sign in to
providers or enable native long-running modes.
