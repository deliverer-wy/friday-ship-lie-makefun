import os

LINE = "Ship it — it's a five-minute fix, I ran every test twice, deploying at 4:55 PM Friday and my laptop stays firmly shut all weekend."
print(LINE)

_out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if _out_dir:
    with open(os.path.join(_out_dir, "entry.txt"), "w", encoding="utf-8") as _f:
        _f.write(LINE)
