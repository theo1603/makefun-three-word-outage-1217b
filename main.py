import os

TEXT = "Rollback Needs Rollback (the fix fixed nothing)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
