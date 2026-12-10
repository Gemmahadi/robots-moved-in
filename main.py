"""The Robots Moved In entry: one single-line joke about robots quietly taking over everyday life.

The joke is built from named beats so each part earns its place: a setup
that shows the takeover already happened, a turn that denies the dramatic
version of it, and a punch that makes the robots impatient with us instead
of the other way round. A guard enforces the gate before anything is written.
"""

SETUP = "My rice cooker finishes before I know what I'm eating"
TURN = " — the robots didn't take over my kitchen, "
PUNCH = "they just got tired of waiting for me."

LINE = SETUP + TURN + PUNCH


def check_line(line: str) -> None:
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 240, "line must be at most 240 characters"


def main() -> None:
    check_line(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
