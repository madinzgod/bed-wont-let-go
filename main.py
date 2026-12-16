import os

# The bed's excuse, in the bed's own voice.
text = (
    "Stay. Outside this blanket it's cold, your socks are on the "
    "floor accusing you, and I already told the alarm you died. "
    "I lied for you. The least you can do is lie in me."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
