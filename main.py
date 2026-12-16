import os

# The bed's excuse, in the bed's own voice.
text = (
    "I'm not keeping you. I'm keeping the warm spot, the phone "
    "charger, and the version of you that had plans. Get up and "
    "all three file for custody. Also, I told the alarm you died."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
