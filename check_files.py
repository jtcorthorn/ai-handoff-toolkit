"""Compare a reviewed file with the copy found by the receiver. Read-only outside the demo."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile


def digest(stream):
    result = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        result.update(block)
    return result.hexdigest()


def compare(approved: Path, received: Path) -> dict:
    """A missing file, a read failure or two names for one file leave delivery unverified."""
    try:
        if not approved.is_file() or not received.is_file():
            return {'status': 'incomplete', 'reason': 'missing or unreadable file'}
        with approved.open('rb') as source, received.open('rb') as copy:
            before = [os.fstat(f.fileno()) for f in (source, copy)]
            if os.path.samestat(*before):
                return {'status': 'incomplete', 'reason': 'same file on both sides'}
            left, right = digest(source), digest(copy)
            for prior, path in zip(before, (approved, received)):
                after = path.stat()
                if (not os.path.samestat(prior, after) or prior.st_size != after.st_size
                        or prior.st_mtime_ns != after.st_mtime_ns):
                    return {'status': 'incomplete', 'reason': 'file changed during comparison'}
    except OSError as error:
        return {'status': 'incomplete', 'reason': type(error).__name__}
    return {'status': 'match' if left == right else 'different',
            'approved_sha256': left, 'received_sha256': right}


def demo():
    with tempfile.TemporaryDirectory() as tmp:
        a, b = Path(tmp)/'approved.txt', Path(tmp)/'received.txt'
        a.write_text('Pilot only')
        b.write_text('All stores')
        before = compare(a, b)
        shutil.copyfile(a, b)
        after = compare(a, b)
        return {'pass': before['status']=='different' and after['status']=='match',
                'before': before, 'after': after}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demo', action='store_true', help='Run a fictional product launch')
    parser.add_argument('--approved', type=Path, help='Independently reviewed original')
    parser.add_argument('--received', type=Path, help='Separate file found at the destination')
    args = parser.parse_args()
    if args.demo:
        if args.approved or args.received:
            parser.error('Use --demo alone')
        result = demo()
        code = 0 if result['pass'] else 1
    else:
        if not (args.approved and args.received):
            parser.error('Provide both --approved and --received, or use --demo')
        result = compare(args.approved, args.received)
        code = {'match': 0, 'different': 1, 'incomplete': 2}[result['status']]
    print(json.dumps(result, indent=2))
    return code


if __name__ == '__main__':
    raise SystemExit(main())
