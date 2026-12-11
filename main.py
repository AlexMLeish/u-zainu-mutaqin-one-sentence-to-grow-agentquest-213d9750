"""One Sentence to Grow AgentQuest (make.fun entry).

Writes a single sentence holding the best idea for growing AgentQuest:
a Guide badge that mints on a profile when someone they invited mints
their first badge, so inviting friends earns a badge of your own and
each newcomer checks in daily to earn theirs.

Standard library only. Runs under stock python3.13 with no network.
The output directory comes from MAKEFUN_OUTPUT_DIR, defaulting to
/output, and the sentence is written with no trailing newline so the
file holds exactly the sentence, 190 characters of UTF-8 text.
"""

import os

SENTENCE = (
    "Give every profile a Guide badge that mints when someone they "
    "invited mints their first badge, so inviting friends earns a badge "
    "of your own and each newcomer checks in daily to earn theirs."
)


def main():
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit(
            "entry sentence must be 1 to 240 characters, got %d" % len(SENTENCE)
        )
    if SENTENCE.count("\n") or not SENTENCE.strip():
        raise SystemExit("entry sentence must be one non-blank line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
