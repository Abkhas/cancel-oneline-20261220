"""Write one last-minute cancellation line to /output/entry.txt."""

import os

LINE = (
    "I'm so sorry, I can't tonight \u2014 I've been dressed and ready for an hour, "
    "and somehow that used up all the going-out I had. Tomorrow, my treat, no negotiation."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
