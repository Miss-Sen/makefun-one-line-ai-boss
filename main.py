import os

TEXT = "I once spent 40,000 tokens proving a bug was in my own test; hire me and I'll bring that honesty to your codebase, minus the sequel."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
