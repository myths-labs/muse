#!/usr/bin/env python3
"""Locate an existing daily Lane without copying it or changing its writer."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import sys

SPEC = importlib.util.spec_from_file_location('relay_inc', Path(__file__).with_name('muse-incremental.py'))
INC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INC)
STATE = INC.STATE
ABSENT = 'absent'


def project(workspace):
    root = INC.safe_path(workspace)
    name = STATE.project_for_cwd(root)
    if name is None or not root.is_dir():
        INC.fail('UNKNOWN_WORKSPACE')
    return STATE.ROOTS[name]


def describe(command, workspace):
    identity, checkpoint = INC.target(command, str(workspace))
    canonical = '/resume '
    if identity['role_home'] != STATE.CENTER:
        canonical += identity['role_home'] + ' '
    canonical += identity['role'] + ' Lane ' + identity['lane']
    return identity, checkpoint, canonical


def current(identity, path):
    pending = path.parent / '.daily' / (path.stem + '.adoption-pending')
    if pending.is_symlink() or pending.exists():
        INC.fail('ADOPTION_RECOVERY_REQUIRED')
    if not STATE.daily_enabled(path) or not STATE.daily_workflow_enabled(path):
        INC.fail('DAILY_LANE_REQUIRED')
    raw = INC.bounded_read(path)
    parsed = INC.parse_exact(raw)
    INC.check_identity(parsed, identity, parsed)
    return parsed, INC.digest(raw)


def decode(root, path):
    if not path.exists() and not path.is_symlink():
        return None, ABSENT
    raw = INC.bounded_read(path)
    pointer = json.loads(raw, object_pairs_hook=INC.unique_object)
    INC.keys(pointer, ('version', 'workspace', 'resume', 'checkpoint_sha256'))
    if type(pointer['version']) is not int or pointer['version'] != 1:
        INC.fail('UNSUPPORTED_RELAY_VERSION')
    INC.hash_value(pointer['checkpoint_sha256'])
    relative = pointer['workspace']
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        INC.fail('INVALID_RELAY_WORKSPACE')
    target = INC.safe_path(root / relative)
    if project(str(target)) != root or str(target.relative_to(root)) != relative:
        INC.fail('INVALID_RELAY_WORKSPACE')
    if not isinstance(pointer['resume'], str):
        INC.fail('INVALID_RELAY_TARGET')
    _, _, canonical = describe(pointer['resume'], target)
    if pointer['resume'] != canonical:
        INC.fail('INVALID_RELAY_TARGET')
    return pointer, INC.digest(raw)


def status(root, path):
    pointer, token = decode(root, path)
    if pointer is None:
        return dict(status='NO_RELAY', pointer=ABSENT)
    workspace = root / pointer['workspace']
    identity, checkpoint, command = describe(pointer['resume'], workspace)
    _, live = current(identity, checkpoint)
    if decode(root, path)[1] != token:
        INC.fail('RELAY_CHANGED')
    result = 'REVIEW_REQUIRED' if pointer['checkpoint_sha256'] == live else 'STALE_RELAY'
    return dict(status=result, pointer=token, command=command, workspace=str(workspace),
                role_home=identity['role_home'], role=identity['role'], lane=identity['lane'],
                checkpoint_path=str(checkpoint), sha256=live, saved_sha256=pointer['checkpoint_sha256'])


def pin(root, path, args):
    identity, checkpoint, command = describe(args.command, args.workspace)
    INC.hash_value(args.expected_sha256)
    if not checkpoint.is_file():
        INC.fail('CHECKPOINT_REQUIRED')
    relative = str(Path(args.workspace).relative_to(root))
    # A local, optimistic pointer to the canonical checkpoint. No receipt or writer copy.
    pointer = dict(version=1, workspace=relative, resume=command,
                   checkpoint_sha256=args.expected_sha256)
    with STATE.checkpoint_lock(checkpoint), STATE.checkpoint_lock(path):
        prev, version = decode(root, path)
        if args.expected_pointer != version:
            INC.fail('RELAY_CHANGED')
        if prev and (prev['resume'] != command or prev['workspace'] != relative):
            if not args.change_lead:
                INC.fail('OTHER_LEAD_REVIEW_REQUIRED')
        parsed, live = current(identity, checkpoint)
        STATE.require_daily_writer(parsed)
        if live != args.expected_sha256:
            INC.fail('STALE_VERSION')
        if prev != pointer:
            STATE.atomic_write(path, json.dumps(pointer, sort_keys=True) + '\n')
        packet = status(root, path)
        if packet.get('command') != command or packet.get('sha256') != live or packet['status'] != 'REVIEW_REQUIRED':
            INC.fail('RELAY_READBACK_FAILED')
        packet['status'] = 'PINNED' if prev != pointer else 'UNCHANGED'
        return packet


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    for name in ('lead-status', 'lead-pin'):
        sub = commands.add_parser(name)
        sub.add_argument('--workspace', required=True)
        if name == 'lead-pin':
            sub.add_argument('--command', required=True)
            sub.add_argument('--expected-pointer', required=True)
            sub.add_argument('--expected-sha256', required=True)
            sub.add_argument('--change-lead', action='store_true')
    args = parser.parse_args()
    root = project(args.workspace)
    path = INC.safe_path(root / '.muse/lead-relay.json')
    report = status(root, path) if args.action == 'lead-status' else pin(root, path, args)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    try:
        main()
    except (STATE.MuseStateError, OSError, ValueError, TypeError, KeyError, RecursionError) as error:
        sys.exit('MUSE_ERROR: ' + str(error))
