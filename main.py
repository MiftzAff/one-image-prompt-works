#!/usr/bin/env python3
"""Print one reusable image prompt that always lands a concrete scene."""

PROMPT = (
    "[Subject] caught mid-action beside a rainy window, eye-level, "
    "lived-in room, chipped mug in hand, unposed, colors as found.\n"
)


def main() -> None:
    print(PROMPT, end="")


if __name__ == "__main__":
    main()
