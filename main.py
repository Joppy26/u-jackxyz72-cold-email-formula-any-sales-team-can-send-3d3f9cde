#!/usr/bin/env python3
"""Emit the send-ready cold email formula as entry.txt."""

import os
from pathlib import Path

FORMULA = """PICK A SUBJECT
- [First name], idea for [Company]'s [team]
- Congrats on [trigger], [First name]
- [Outcome] for [Company], minus [friction]
- [First name], worth a two-minute look?

BEFORE YOU SEND (one minute)
trigger = a hire, launch, funding or expansion you can name.
pain = the bottleneck that trigger creates.
proof = one similar customer, one number, one timeframe.

Hi [First name],

Noticed [Company] just [trigger]. That usually stretches [team] on [pain], and the hidden cost is [cost].

We helped [peer company] reach [outcome] in [timeframe] by [method in plain words], with no [friction].

Want the two-minute version mapped to [Company]? Reply "yes" and it is in your inbox today. No meeting attached.

Best,
[Sender]
[Title], [Company]

BUMP ON DAY THREE (reply in thread)
Hi [First name], floating this back up. If [pain] is not a priority, a quick "no" closes the loop. If it is, reply "yes" and I will send the example.

[Sender]
"""


def write_entry() -> Path:
    body = FORMULA.strip() + "\n"
    assert 1 <= len(body) <= 1000, len(body)
    for marker in ("PICK A SUBJECT", "BUMP ON DAY THREE", 'Reply "yes"'):
        assert marker in body, marker
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(body, encoding="utf-8", newline="\n")
    return target


if __name__ == "__main__":
    write_entry()
