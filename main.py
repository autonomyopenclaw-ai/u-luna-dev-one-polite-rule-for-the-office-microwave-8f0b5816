"""One polite rule for the shared office microwave.

Writes a single ultra-polite rule to /output/entry.txt
"""
import os

RULE = "Please cover your plate: no one should have to guess what you had for lunch from the ceiling."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(RULE)
print(f"wrote {len(RULE)} characters to {path}")