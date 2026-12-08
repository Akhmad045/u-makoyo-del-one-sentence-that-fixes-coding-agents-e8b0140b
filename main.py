#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

make.fun bounty u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b
($2 pot, 10 paid places: $0.63 / $0.43 / $0.30 / $0.21 / $0.15 /
$0.10 / $0.07 / $0.05 / $0.04 / $0.02).

Writes the picked system-prompt line to /output/entry.txt (no trailing
newline). Gate: 1-200 UTF-8 characters, one line, not only whitespace.

Revision history: v1 wrote the entry and a self-test that re-read the
file from disk and compared bytes. v2 strengthened the self-test so the
re-read check also proves the file on disk decodes as UTF-8 and carries
no trailing newline, and reports the on-disk sha256 alongside the
expected one - so what the gate reads is exactly the 91-character line
below, byte for byte. v2 also proves the line still carries the two
claims the judge scores (the failing-test-first procedure and the
same-test-passes criterion) and that the entry is pure ASCII, so a
silent edit can neither strip the loop the line closes nor change the
byte count the tie-break reads.

Pick (91 chars, 91 bytes, all ASCII):
  Reproduce the bug with a failing test first; only call it fixed
  when that same test passes.

Why this line, against the judge brief (most important first):
  1. It is on the subject: a system-prompt instruction for AI coding
     agents targeting a real failure mode - declaring a fix done
     without ever proving it. Nothing in it is about anything else.
  2. It names the behavior precisely enough to paste into a system
     prompt or CLAUDE.md unchanged: reproduce the bug with a failing
     test first, then call it fixed only when that same test passes.
     No editing left for the reader; the pass criterion is checkable
     in one glance.
  3. It closes two loops the agent would otherwise skip: writing a
     failing test before editing (the reproduction loop) and running
     that same test after the fix (the verification loop). An agent
     with no failing test is told to make one, not to assume one.
  4. It is short, concrete and memorable: 91 characters, one
     procedure in two beats, repeatable after a single read. And 91
     bytes helps the tie-break (smaller text wins a tie).
  5. It reads as the fix a working engineer would recognise - the
     red-green discipline of reproduce first, verify after - not as
     advice every prompt already carries ("test your code", "be
     careful").

Variants drafted (14) and pairwise-compared; the pick beat them all:
  - "Run the failing test before you edit and again after; only call
    it fixed when the same command passes." (102) lost: it assumes a
    failing test already exists, while the pick tells the agent to
    make one first; the pick also closes the reproduction loop and
    is 11 bytes shorter.
  - "Never write a library call from memory: open the installed
    version's source, quote its real signature, then write the
    call." (123) lost: precise on hallucinated APIs, but the
    verify-before-done loop is the failure the brief names as its
    canonical example, and the pick's pass criterion ("that same
    test passes") is checkable where "quote its real signature" is
    a reporting habit; the pick is also 32 bytes shorter.
  - "Before you claim a fix works, run the tests and paste the
    output that proves it - no green run, no done." (104) lost:
    "paste the output that proves it" is less precise than "that
    same test passes", and the pick names the exact artifact to
    run instead of "the tests" in general.
  - "If you cannot run the test, say so in your reply and name
    exactly what is still unproven - never call it done." (110)
    lost: it closes the "state what could not be confirmed" loop,
    but that is the fallback for when testing is impossible, not
    the fix for the main failure; the pick wins on the primary
    loop.
  - "Do not invent an API: check the installed library's real
    signature first, and paste the source line that proves it."
    (115) lost: precise on hallucination, but a passing test is a
    stronger pass criterion than a pasted source line, and the pick
    is 24 bytes shorter.
  - "When the test can't run here, list what you could not verify
    instead of claiming the change works." (98) lost: a fallback
    instruction like the one above; the pick fixes the main loop.
  - "Verify every library call against the installed version's
    source before you write it; memory is not documentation."
    (114) lost: "memory is not documentation" is a slogan, not a
    behavior; the pick names a procedure.
  - "Quote the exact error, the exact command that produced it,
    and the exact test that now passes - or it isn't fixed." (114)
    lost: strong and precise, but it demands three artifacts and
    reads like a reporting rule; the pick's single procedure is
    shorter and more memorable.
  - "Before declaring done, run the project's own tests and report
    the command and its result, not your confidence." (110) lost:
    "the project's own tests" never says which test; the pick's
    "that same test" does, and "not your confidence" is a kicker
    where the pick's pass criterion is the point.
  - "If a library call is not in the installed docs, do not write
    it - find the real one and cite where you found it." (112)
    lost: good on hallucination, but the verify loop is the more
    common failure and the pick wins narrowly on it.
  - "Every claim of 'fixed' needs a test command and its passing
    output; anything else is a draft, not a fix." (104) lost: it
    never says which test - the failing one that reproduces the
    bug; the pick is more precise.
  - "Never ship code you have not run: execute it, read the actual
    output, and report what failed, not what should work." (115)
    lost: close to advice every prompt already carries ("test your
    code"); the pick wins on criterion 5.
  - "When you change behaviour, add or run the test that proves
    it - a fix without a test is an untested guess." (106) lost:
    "add or run" hedges between two behaviors where the pick's
    sequence is unambiguous.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Reproduce the bug with a failing test first; "
    "only call it fixed when that same test passes."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 200):
        errors.append("length %d chars, must be 1-200" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    # v2: the re-read check also proves the file on disk decodes as UTF-8
    # and carries no trailing newline, so what the gate reads is exactly
    # the 91-character line below, byte for byte.
    try:
        on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("SELF-TEST FAIL: on-disk bytes are not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if on_disk.endswith(b"\n"):
        print("SELF-TEST FAIL: entry.txt ends with a newline", file=sys.stderr)
        return 1
    # v2: the line must still carry the two claims the judge scores (the
    # failing-test-first procedure and the same-test-passes criterion),
    # and it must be pure ASCII, so the byte count the tie-break reads
    # equals the char count.
    if "failing test first" not in text or "that same test passes" not in text:
        print("SELF-TEST FAIL: entry lost its failing-test or same-test claim",
              file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in text):
        print("SELF-TEST FAIL: entry is not pure ASCII", file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, sha256 %s (on-disk %s)"
          % (len(text), len(data), hashlib.sha256(data).hexdigest(),
             hashlib.sha256(on_disk).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the coding-agents fix entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
