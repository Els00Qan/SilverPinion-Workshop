"""Return 0 when index.json differs from HEAD only in generated_at.

Used by the publish job to avoid creating an empty timestamp-only commit.
"""
import json
from pathlib import Path
import subprocess
import sys


def main() -> int:
    current = Path('index.json')
    if not current.is_file():
        return 1
    new = json.loads(current.read_text(encoding='utf-8'))
    try:
        old = json.loads(subprocess.check_output(
            ['git', 'show', 'HEAD:index.json'], text=True, encoding='utf-8'))
    except subprocess.CalledProcessError:
        return 1
    for document in (new, old):
        if isinstance(document, dict):
            document.pop('generated_at', None)
    return 0 if new == old else 1


if __name__ == '__main__':
    raise SystemExit(main())
