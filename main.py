import os

# Entry for make.fun: The Office One-Liner Open.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "The office printer has been 'warming up' since Tuesday, which is longer than my last three relationships and with roughly the same output."
# 138 characters — inside the 1–280 character gate. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
