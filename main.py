#!/usr/bin/env python3
"""Write the cold email formula entry to /output/entry.txt."""

import os

ENTRY = """SUBJECT (pick one)
1. [Name], one idea for [Company]
2. Noticed [trigger] at [Company]
3. [Company]: [result] without [hassle]?
4. Quick question on [task], [Name]

FILL (60 sec): [trigger]=recent hire, launch or change; [pain]=costly bottleneck; [result]=measurable win; [proof]=similar customer + number/time.

Hi [Name],

Saw [Company]'s [trigger]. Teams at that stage usually hit [pain], and it quietly costs [cost: hours, money or missed deals].

We help [peer type] get [result] by [how, in five words], without [hassle]. [Proof: e.g. Acme cut X by 30% in 6 weeks.]

Open to a look? Reply "send" and I'll share a 2-minute example tailored to [Company]. No call, no deck, no pitch.

Thanks,
[Your name]
[Role] | [Your company]

FOLLOW-UP (day 3, same thread)
Hi [Name], quick bump. Wrong person or bad timing? Reply "no" and I'll close this out. If [pain] matters, reply "send" and the example is yours today.

[Your name]
"""


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-1000 non-whitespace chars.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    for required in ("SUBJECT", "FOLLOW-UP", 'Reply "send"'):
        assert required in ENTRY, required
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
