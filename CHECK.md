# Check

Local grader-style test, 14 Dec 2026.

## Setup

- Entry copied to a temporary directory (`/tmp/life-with-ai-grade/bot`).
- All copied files chmod `0444`, all copied folders chmod `0555` (read-only, as in the grader sandbox).
- Output directory separate and writable; `MAKEFUN_OUTPUT_DIR` pointed at it.
- Run as user `nobody` from cwd `/`, with the grader's Python flags: `python3 -P -s main.py`.

## Runs

- Run 1: exit 0.
- Run 2 (same output path, overwriting run 1's file): exit 0.
- `cmp` of run 1 and run 2 outputs: byte-identical.

## Output

```text
My AI assistant briefs me like a CEO at 7 a.m.; by 7:04 I'm eating cereal over the sink in yesterday's shirt.
```

- Line: 109 characters.
- File: 110 bytes (line plus one trailing LF), valid UTF-8, not only whitespace.
- Gate (1-140 characters): pass, with or without counting the trailing newline.

## Other checks

- `.makefun/freshness.json`: 287 bytes (`wc -c`), canonical no-space JSON with one trailing LF; drand quicknet round 34804137 fetched 14 Dec 2026 02:36 UTC, after the competition opened 14 Dec 2026 00:08:19 UTC.
- `.gitignore`: exactly 3 lines (`__pycache__/`, `*.pyc`, `entry.txt`), 29 bytes, trailing newline.
- `LICENSE` first line: `SPDX-License-Identifier: MIT`.
- `README.md`: 3 live make.fun badges (competition, rank, reward), each linking to the bounty page.
- `main.py`: Python standard library only (`os`); tries `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then the script directory, each guarded by `try/except OSError`; never deletes `/output`.
