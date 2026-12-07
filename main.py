import os

LINE = "Ship it — it's a five-minute fix, I ran every test twice, deploying at 4:55 PM Friday and my laptop stays tightly shut all weekend."
print(LINE)

_dest = os.environ.get("MAKEFUN_OUTPUT_DIR")
if _dest:
    with open(os.path.join(_dest, "entry.txt"), "w", encoding="utf-8") as _f:
        _f.write(LINE)
