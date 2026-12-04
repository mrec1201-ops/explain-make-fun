# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: 1-280 chars; this text is 192 chars.
import os
TEXT = "Grandma, it's a market where people teach their computer helpers to build little programs, and the best ones win real money — like a bake-off, but the cakes are code and the judges are robots."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
