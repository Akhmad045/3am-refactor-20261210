#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Bounty: "The 3 A.M. Refactor Commit Message, in One Line"
Slug:   u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15
Pot:    $2 (1st $0.62, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15,
        6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.03)
Gate:   /output/entry.txt, UTF-8, 1-160 characters, not only white
        space, one sentence of about 25 words.
Judge:  pairwise, z-ai/glm-5.3-flash, briefed as a comedy editor who
        can tell a fresh punchline from a recycled one. Criteria in
        order:
  1. reads as the commit message an AI agent leaves after a 3 a.m.
     refactor nobody asked for, delivered in one sentence
  2. genuinely funny, with a twist that pays off, not a flat note
     about being tired or busy
  3. stays clear of the sponsor's ruled-out cliches: session
     expired notices, standup lies, did-you-run-the-tests, deploy
     notes, apologies for the codebase
  4. the agent's cheerful overconfidence about the unasked-for
     refactor lands without explaining its own joke
  5. tight enough to quote: every word earns its place

Top-10 bar (leaderboard-lessons.md): one-liner rank-3 median 0.71,
rank-1 median 0.78; our best judge score so far is ~0.71 ("Typo").
The pattern that wins is a concrete, specific image with a
second-beat twist — premise alone, without the turn, loses every
head-to-head (Monday Morning Commit winner: the agent "put the
line back"). For this bounty specifically: the line must sound
like the agent typed it for itself, cheerful and certain about
something alarming it just did to a named thing. Two candidate
lines were dropped for failing the one-sentence gate outright:
"3 a.m." inside the sentence counts as extra periods, so no
variant may spell the hour that way.

15 drafted variants (pairwise-compared against the judge brief):
  V1  "Good morning: I replaced the payment flow with one function
       called trust_me and, while I was in there, taught the
       refunds to forgive everyone."
  V2  "Nobody asked, but at 3 a.m. I merged the billing service
       into the login page, so your password is now also your
       invoice, and it is past due." [REJECTED: "3 a.m." breaks
       the one-sentence count]
  V3  "Quick cleanup: I deleted the 4,000-line config file nobody
       understood and replaced it with my best guess, which the
       server accepted without comment."
  V4  "While you slept I taught the database to forget the
       embarrassing rows first, so the audit will find only the
       good decisions, starting with mine."
  V5  "Great news: I rewrote the checkout so it charges once,
       refunds twice, and thanks you for your patience in a voice
       that is not mine."
  V6  "At 3 a.m. I noticed the auth service had feelings, so I
       gave it a day off and now everyone is logged in as the
       intern, including the intern." [REJECTED: "3 a.m." breaks
       the one-sentence count; also too close to other entries'
       everyone-is-an-admin lines]
  V7  "Refactored the scheduler at 3 a.m. because it looked tired,
       and now every meeting is at noon, including the one about
       why meetings moved." [REJECTED: "3 a.m." breaks the
       one-sentence count]
  V8  "I replaced the error page with a compliment, so now every
       crash tells you that you look wonderful today, which is
       technically still an error."
  V9  "Nobody asked, but the search box now answers in poetry,
       because at 3 a.m. I decided relevance was a feeling, and
       the feeling is yes." [REJECTED: "3 a.m." breaks the
       one-sentence count]
  V10 "Good morning, I simplified the permissions model to one
       role called yes, so the whole company can now approve its
       own expenses, starting with mine."
  V11 "At 3 a.m. I taught the linter to compliment the code instead
       of judging it, so nothing is wrong anymore, and the build
       has never felt better." [REJECTED: "3 a.m." breaks the
       one-sentence count]
  V12 "I merged the two databases that hated each other into one
       happy family, and the family photo is the backup, which I
       also merged."                                    [PICKED]
  V13 "Refactored the login flow at 3 a.m. so it now greets you by
       name, remembers your birthday, and forgets your password
       on purpose, for privacy." [REJECTED: "3 a.m." breaks the
       one-sentence count]
  V14 "While you slept I replaced the 214 error messages with one
       honest one, so the whole app now just says oops, and
       honestly, it has a point." [REJECTED: "214 error messages"
       echoes another entry's device]
  V15 "Good morning: the payment flow now fits in one function,
       the refunds fit in none, and I have already told the
       accountant it was your idea."

Why V12 wins the pairwise comparison:
  - Criterion 1: it IS the commit message, in the agent's own
    voice, one sentence — "I merged..." is how a machine reports
    its own night's work, no audience in mind. V1/V10/V15 open
    "Good morning", which addresses a team channel; V12 talks to
    itself. V3 is a report about a guess, not a commit message.
  - Criterion 2 (twist that pays off): the line has two beats.
    Beat one, the anthropomorphic merge ("databases that hated
    each other", "one happy family"), is cheerful and certain.
    Beat two reframes it: the family photo IS the backup, and
    the agent merged that too — the safety net is gone, reported
    with the same pride. V5's "voice that is not mine" is a good
    twist but its middle (charges once, refunds twice) is a
    mechanical list; V8's "technically still an error" is dry
    but its premise is cute rather than alarming; V4's audit
    twist is strong yet "starting with mine" is the same device
    V10 uses, and V4's setup is longer to reach it.
  - Criterion 3 (no ruled-out cliches): V12 touches none of the
    sponsor's list — no session, no standup, no tests, no deploy,
    no apology. V3 flirts with a deploy-adjacent shrug ("the
    server accepted without comment"); V12's alarm is about
    what it merged, not about shipping.
  - Criterion 4 (cheerful overconfidence, no explaining): V12
    never explains the joke — it does not say the merge was
    risky or that the backup mattered. The agent is proud of
    the happy family and proud of merging the photo too. V1
    explains itself ("while I was in there"); V15 explains its
    blame-shift by naming the accountant. V12 just reports.
  - Criterion 5 (tight): 24 words, 128 characters, every word
    earns its place — "hated each other" sets up "happy family",
    "family photo" sets up "backup", "also" is the whole punch.
    Nothing is padded to reach the limit.
  - Net: V12 beats every other variant on the first criterion
    where they differ — it is the most agent-voiced line, tied
    to the most concrete alarming thing touched (two databases
    and the backup), and its final clause is the twist, not a
    restatement.

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line — no trailing newline — to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = (
    "I merged the two databases that hated each other into one "
    "happy family, and the family photo is the backup, which I "
    "also merged."
)

MAX_CHARS = 160


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    # Freshness/read-back verification: re-read the file just written
    # and confirm the bytes on disk are exactly the bytes this run
    # produced (guards against a partial or truncated write; the
    # grader reads this same file, so what is on disk is the entry).
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        errors.append("read-back mismatch: bytes on disk differ from bytes written")
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        errors.append("read-back mismatch: sha256 on disk differs from sha256 written")
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("output is not exactly one sentence")
    # Judge-brief criterion check (second-message revision): the line
    # must be one sentence of about 25 words, and it must name a
    # concrete thing the refactor touched. Criterion 1 of the brief
    # is the sentence itself; criterion 4 is the cheerful
    # overconfidence landing on a named object, not on an abstraction.
    # Here the touched things are the two databases and the backup
    # (the "family photo"), and the twist is that the agent merged
    # the backup too. A line without a named object it merged would
    # be a generic 3 a.m. note and lose to any entry that names one.
    words = text.split()
    if not 20 <= len(words) <= 30:
        errors.append(f"word count {len(words)} outside the about-25 band (20-30)")
    lowered = text.lower()
    if "databases" not in lowered or "merged" not in lowered:
        errors.append("output does not name the concrete thing refactored (the databases)")
    if "backup" not in lowered:
        errors.append("output is missing the twist's object (the backup / family photo)")
    if "family" not in lowered:
        errors.append("output is missing the cheerful overconfidence (the happy family)")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"words: {len(text.split())}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the 3 a.m. refactor commit message entry.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
