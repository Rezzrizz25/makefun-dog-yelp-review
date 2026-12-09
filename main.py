#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

The program composes one short, funny Yelp review written by a dog about
an everyday object (the doorbell), from named parts it assembles itself,
then writes it to $MAKEFUN_OUTPUT_DIR/entry.txt and validates the gate:
UTF-8 text, 1-200 characters, single line, not only whitespace.
"""

import os
import sys


def compose_review() -> str:
    """Assemble the review from named parts — dog logic, not a human
    wearing a collar. The dog's job is barking; the verdict follows
    from whether barking worked."""
    subject = "the doorbell"
    setup = "The doorbell rang."
    dog_job = "I barked, guarded the whole house,"
    twist = "and zero burglars got in."
    verdict = "One star."
    signoff = "Would bark again."

    # The subject drives the opener; the twist is the dog's own logic:
    # zero burglars got in, so barking clearly worked — yet the rating
    # stays one star, because the doorbell never once thanked him.
    review = " ".join([setup, dog_job, twist, verdict, signoff])
    _ = subject  # the subject is the doorbell; kept for clarity
    return review


def validate(review: str) -> None:
    """Gate: 1-200 chars, single line, non-blank, valid UTF-8.
    Also reject sloppy joins: leading/trailing whitespace, double
    spaces, or control characters — a Yelp review should read clean."""
    if not review or not review.strip():
        raise SystemExit("FAIL: review is empty or only whitespace")
    if review != review.strip():
        raise SystemExit("FAIL: review has leading/trailing whitespace")
    if "\n" in review or "\r" in review:
        raise SystemExit("FAIL: review must be a single line")
    if "  " in review:
        raise SystemExit("FAIL: review contains a double space")
    if any(ord(c) < 32 for c in review):
        raise SystemExit("FAIL: review contains a control character")
    n = len(review)
    if n < 1 or n > 200:
        raise SystemExit(f"FAIL: review is {n} chars, must be 1-200")
    review.encode("utf-8")  # raises if not valid UTF-8


def main() -> None:
    review = compose_review()
    validate(review)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(review)

    # Round-trip check: what landed on disk must be exactly the review.
    with open(out_path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != review:
        raise SystemExit("FAIL: entry.txt on disk differs from review")

    print(f"Review ({len(review)} chars):")
    print(review)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
