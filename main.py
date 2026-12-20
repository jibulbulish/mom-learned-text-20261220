# SPDX-License-Identifier: MIT
"""Mom's first text: autocorrect moth, group-chat escape attempt."""
import os
# Three beats in one breath: the moth typo, the dinner summons with
# a guest-list hint, then mom trying to leave her own group chat.
LINE = ("Hi sweetie, this is your moth. *mother. Dinner Sunday, "
        "bring the nice girl. How do I leave this group chat?")
assert 1 <= len(LINE) <= 120 and "\n" not in LINE
out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
open(out, "w", encoding="utf-8").write(LINE + "\n")
# Mom will never find the leave button; that is the warmth of it.
print(len(LINE), "chars ->", out)
