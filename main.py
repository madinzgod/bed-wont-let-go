import os

# The bed's excuse, in the bed's own voice.
text = (
    "Stay. I hold the warm spot, your charger, one sock, and the "
    "dream where you're rich, on time, and better dressed. I "
    "told the alarm you died; get up now and you make me a liar "
    "in front of the whole bedroom."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
