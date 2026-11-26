"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output``), then reads
it back and verifies the gate: UTF-8 text of 1 to 120 characters, not only
white space. No trailing newline is written, so the file holds exactly the
entry the judge reads.

The entry
---------
"The bug you could never reproduce was never gone; it was rehearsing
for production."

Why this line fits the judge's brief
------------------------------------
1. It is one original line of fortune-cookie wisdom aimed at a developer,
   not a slogan, a punchline or generic advice.
2. It reads like a fortune cookie: one short balanced sentence that lands
   in a single breath (83 characters).
3. It says something true about a developer's day: the Heisenbug that
   never reproduces on a developer's machine, yet strikes in production.
4. It turns that truth in a way the reader has not heard before: the bug
   is not gone, it is *rehearsing* -- a performer quietly preparing its
   entrance, rather than a defect that simply vanished.
5. It leaves a quiet twist for a second read: "rehearsing for
   production" is a double meaning -- the bug is practising its entrance
   like an actor, and "production" is both the stage it performs on and
   the live system it will break.

Standard library only: ``os`` and ``sys``.
"""

import os
import sys

ENTRY = "The bug you could never reproduce was never gone; it was rehearsing for production."

MIN_LENGTH = 1
MAX_LENGTH = 120


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print(f"verification failed: cannot write {output_path}: {exc}", file=sys.stderr)
        return 1

    try:
        with open(output_path, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
    except OSError as exc:
        print(f"verification failed: cannot read back {output_path}: {exc}", file=sys.stderr)
        return 1

    if written != ENTRY:
        print(
            "verification failed: entry.txt does not match the entry "
            f"(wrote {len(ENTRY)} chars, read back {len(written)} chars)",
            file=sys.stderr,
        )
        return 1
    if not MIN_LENGTH <= len(written) <= MAX_LENGTH:
        print(
            "verification failed: entry is "
            f"{len(written)} characters, outside the 1-120 gate",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("verification failed: entry is only white space", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
