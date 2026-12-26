"""No Worries, Practised.

Revision from v1: the generic shrug had no scene and no personal detail.
v2 grounds the vanished typing dots in one lived-in moment — finishing
cold noodles standing at the sink while rehearsing a breezy reply — so
the punchline lands on the message that never came, not on indifference.
Verified: output is 128/140 chars, single line, no trailing newline.
"""

import os

LINE = "Typing… typing… gone. I finished my cold noodles standing at the sink, practising 'no worries!' for the message that never came."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
