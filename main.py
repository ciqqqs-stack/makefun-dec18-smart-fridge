import os
ENTRY = "Family group chat: fourth 2 AM visit tonight — he has stared at the same leftover chicken three times and somehow expects it to have become cake by now."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
