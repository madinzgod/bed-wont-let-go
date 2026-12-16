import os

# The bed's excuse, in the bed's own voice.
text = (
    "Stay. I hold the warm spot, your charger, one sock, and the "
    "dream where you're rich and on time. I already told the "
    "alarm you died - don't make me a liar by getting up."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
