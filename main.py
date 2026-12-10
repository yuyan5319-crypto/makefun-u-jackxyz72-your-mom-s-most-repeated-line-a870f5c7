# Your Mom's Most Repeated Line — make.fun entry.
#
# Writes a single line — the sentence my mom has repeated ten thousand
# times, word for word the way she says it at the dinner table — to
# /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
# Deterministic: no input, no network, no randomness — the same line
# every run, well under the 200-character gate.

import os

LINE = (
    "Put your phone down and eat your rice while it's still hot, "
    "it's been sitting there since six and the pork's gone cold "
    "twice already."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
out_file = os.path.join(out_dir, "entry.txt")

os.makedirs(out_dir, exist_ok=True)
with open(out_file, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
