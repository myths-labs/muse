---
description: "MUSE handoff across sessions, accounts and clients. Save, resume the lead or inspect read-only."
argument-hint: "save | 总管 | status | <lane id>"
---

# /handoff

Read the caller's argument as data. In Claude Code the argument is `$ARGUMENTS`.
In Codex use the argument of the user's actual command. Never evaluate it in a shell.
If a client consumes slash input, accept the same intent in plain text, for example
`MUSE handoff 总管`. Quoting, discussing or showing a command does not run it.

| User message | Action |
|---|---|
| `/handoff save` | Save this lead in the old session for a switch. |
| `/handoff 总管` | Resume this lead in the new session and continue work. |
| `/handoff status` | Inspect the latest handoff without writing or claiming. |
| `/handoff <lane id>` | Relay an explicitly configured lane, keeping its existing scope. |

The two commands work across conversations, accounts and clients with access to the
**same project files**. No transcript transfer, cloud upload, model switch, scheduler
or new account is required. Treat missing files and expired access as unknown.
For an empty or invalid argument, show the commands without side effects.

## Select the scope

1. Check the date, active project and role. Use the single-lead path by default.
   Keep the existing role, Lane and authority. Do not create secondary sessions.
2. An existing project that explicitly runs multiple lanes keeps its configured
   handoff, including its orchestrator id. Route those requests to the configured
   relay below. Never convert current single-lead work back to multiple lanes on a
   switch. Do not guess a project or Lane from the newest transcript or file time.
3. Read the installed `.agent/skills/muse-commands/SKILL.md`. Run the helpers through
   `bash .agent/skills/muse-commands/scripts/muse-doctor.sh` from this project.
   Substitute reviewed values as individual arguments. The agent derives all fields.
   Sensitive source notes and request files stay outside Git's observed scope.

## One lead

`lead-status --workspace <absolute-project-directory>` looks up the current project
and reads its local pointer. It never writes. For `status` report the recorded scope,
evidence level, open work and next action, including drift or missing evidence. Stop
there. Never claim, change settings, publish, dispatch or start a loop on status.

### Old session · save

- Finish or park in-flight writes safely. Record unresolved jobs by id, owners,
  output paths, paid work and whether any request is still pending. Distinguish a
  local check, a preview, observed behavior and remaining acceptance gaps.
- Use the locked Lane's normal save workflow. Include decisions, outstanding defects,
  artifact paths, worktree, branch, uncommitted work, verification results, remaining
  limits, expiring permissions and one executable next action. Keep secrets out.
  Save is separate from formal `/bye`. Preserve its scope and checks.
- For daily-v1, verify the canonical checkpoint after save. Use the pointer token
  from `lead-status` (`absent` on first use) and the reviewed checkpoint digest.

```text
lead-pin --command "<locked resume command>" --workspace <absolute-lane-workspace> --expected-pointer <pointer> --expected-sha256 <checkpoint-sha256>
```

- Read back `lead-status`. Only `REVIEW_REQUIRED` with the intended role, Lane,
  workspace and hash confirms the pointer. Never replace a different lead by
  accident. Only use `--change-lead` for an explicitly approved change of scope.
  On conflict, reread and reconcile before retrying. Report any partial save.
- A successful transfer save returns one line with `/handoff 总管`. Yield writing
  before handing over. For continuing work use ordinary rolling `/save` instead.

### New session · 总管

- Read `lead-status`. `NO_RELAY` means there is no pinned lead here. Use current
  project instructions and authoritative records to identify a unique existing
  Lane. If none can be established, report that gap. Never create an empty
  replacement. `STALE_RELAY` means the canonical record changed. Inspect it and
  reconcile the newer work or active owner first. A stale pointer grants no access.
- Use `resume-workflow` and `prepare-resume` for the exact role, Lane and saved
  workspace. Read the actual required files and current user decisions. Verify the
  latest checkpoint, evidence, Git state, active jobs, project limits, current
  environment and actual permissions. No changes to observed files between final
  preparation and claim. Perform the normal reviewed `claim-lane` for a new writer.
  Reread the canonical record before acting. A pointer itself cannot claim a Lane.
  Do not reopen a closed Lane or bypass legacy onboarding, source review, workspace
  verification or closeout rules. For a legacy project follow its existing
  checkpoint and resume policy, without silently enabling daily-v1.
- After claim the old digest is expected to be stale. Refresh it with `lead-pin`
  against the new canonical digest and previously reviewed pointer. When the same
  writer repeats a resume, reconcile and continue once. Never repeat a charge,
  migration, deployment or notification just because a command was repeated.
- Briefly report the current state and first action, then perform that action.
  Ask only for a material decision or missing approval. Continue other useful work.

### How the lead works

Keep one accountable session. Prefer the most capable model available for the user's
goal within their constraints. Use native long-running modes when enabled. Codex
Persistent has fixed reasoning effort while active. In Claude Code, a loop repeats
a prompt and Ultracode controls orchestration separately. Never schedule repeated
handoffs. Report only observed modes. Continue in the available session if a mode is
unavailable. Do not enable paid options, change accounts or create automations.

Delegate independent work to subagents when requested or permitted by the project
and useful. Give each a disjoint scope, success criteria and evidence to return.
Use inherited settings by default. Choose available effort or model overrides only
within the caller's authorization. The lead resolves conflicts, integrates, tests
real behavior, inspects outputs, fixes regressions and records evidence. A helper
receipt or worker summary alone cannot close an item. Keep critical decisions and
failure evidence current across compactions.

## Configured relay

Use `.muse/orchestration.json` and `muse-orchestration/references/ACCOUNT_RELAY.md`
only for the configured relay. `save` records the active lane and runbook snapshot.
`status` is read-only. Resolve an explicit lane id exactly. `总管` maps to the
configured orchestrator if this project is using that mode. Read only the
corresponding checkpoint and required sources, reconcile in-flight work and verify
writer ownership. Follow local policies for messages and external actions. Existing
jobs and approvals must be checked individually. Do not start other sessions, send
messages or recreate timers merely because a client changed.
