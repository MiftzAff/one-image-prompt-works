#!/usr/bin/env python3
"""Entry for make.fun bounty "One Image Prompt That Always Works" (https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438).
Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default ./output/entry.txt). Stdlib only. Run: python3 main.py
"""
import os
TEXT = '[Subject] mid-action by a rainy window, eye-level, lived-in room, unposed, colors as found.\nForced detail: rain beading on the frame.'
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
