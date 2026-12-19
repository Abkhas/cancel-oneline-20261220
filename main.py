"""Write one last-minute cancellation line to /output/entry.txt."""

import os

LINE = (
    "so sorry, can't tonight \u2014 got fully dressed at 6:10, sat down 'for one minute', "
    "and it's 7:04 and I'm still in my coat holding my keys like a valet for nobody. "
    "tomorrow, my treat?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 240
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
