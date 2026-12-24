"""Write the two-line image prompt entry to /output/entry.txt."""

import os

ENTRY = (
    "[Subject] mid-action by a rainy window, eye-level, lived-in room, "
    "unposed, colors as found.\n"
    "Forced detail: rain beading on the frame."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
