"""First draft: a generic thought while watching typing dots disappear."""

import os

LINE = "They typed for ages and then stopped, so whatever it was probably was not important anyway."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
