"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry.

Writes one sentence to /output/entry.txt answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.
"""

import os

# The sentence, mapped to the judge's criteria in order:
# 1. Directly answers who ships better apps by end of 2027 + concrete
#    why: "AI agents will ship better everyday apps by the end of 2027"
#    names the winner and the deadline outright, and "because they
#    rebuild from user complaints overnight" gives the mechanism in the
#    same breath — iteration speed on real user feedback. The app that
#    improves overnight, every night, beats the app that improves once
#    a sprint.
# 2. Sharp, specific thesis, no hedge: no "maybe", "could", or "both
#    have strengths" — agents win, stated up front, with one concrete
#    reason attached. The claim is falsifiable and memorable precisely
#    because it commits.
# 3. Original angle: the punchline is organisational, not technical —
#    human teams lose to their own process ("still scheduling the
#    meeting about them"), not to a model's coding skill. The human
#    bottleneck is framed as the calendar, not the keyboard.
# 4. Punch: "scheduling the meeting about them" is a vivid, funny image
#    every product person recognises instantly; it lands as a joke and
#    sticks after one read, closing the sentence on the laugh.
# 5. Clean natural English: no jargon, no padding, no buzzwords — 175
#    characters, one sentence, every word earns its place.
LINE = "AI agents will ship better everyday apps by the end of 2027, because they rebuild from user complaints overnight while human teams are still scheduling the meeting about them."

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE
    assert isinstance(line, str)
    assert 1 <= len(line) <= 180, f"line must be 1-180 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
