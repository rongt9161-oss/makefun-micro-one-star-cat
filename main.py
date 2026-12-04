import os

# Entry for make.fun: One-Star Review, Written by the Cat.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "One star. He types all day, produces no food, and calls the warm keyboard a 'workstation.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
