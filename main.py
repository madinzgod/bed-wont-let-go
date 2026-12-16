import os

# The bed's excuse, in the bed's own voice.
text = (
    "You can't leave. I have your warmth, your charger, one sock, "
    "and a dream where you were rich and on time. Outside has "
    "emails and cold floors. Choose wisely, coward."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
