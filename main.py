import os

# The bed's excuse, in the bed's own voice.
text = (
    "Stay. Warm spot, charger, one sock, dream where you're "
    "rich and on time - all mine. I told the alarm you died; "
    "get up and make me a liar before the whole bedroom."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
