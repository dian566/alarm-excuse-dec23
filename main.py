"""One-line excuse in the alarm clock's own guilty voice.

Drafting notes (my own reasoning while picking the line):
The brief wants the clock itself talking, sheepish, as if it pressed
snooze on its own head. I sketched a few angles: the clock blaming
daylight saving, the clock claiming it whispered instead of ringing,
and the clock taking offence at how it gets treated every morning.
The offence angle felt strongest because it gives a concrete little
scene -- a specific hour, a physical slap -- and then flips the blame:
the owner started it, so the clock retaliated by sleeping in too.
That shared-oversleep ending lands as the twist, and it keeps the
voice apologetic at the start so the clock still sounds guilty rather
than smug. I kept it to a single sentence so it reads in one breath.
"""

import os

ENTRY = (
    "Sorry \u2014 I rang at 7, you slapped me like I owed you money, "
    "so I hit snooze on myself and we both overslept."
)


def validate(line: str) -> str:
    """Enforce the gate locally: one line, 1-160 chars, no links."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} chars, limit is 160")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain links")
    return line


def main() -> None:
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
