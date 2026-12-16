import os

# The bed stands trial and confesses everything.
text = (
    "Your Honor, the bed pleads guilty: it hid your sock, "
    "warmed your spot, bribed the alarm with snooze, and staged "
    "a dream where you're rich, loved, and early. Sentence: five "
    "more minutes, witness pillow bribed. Parole denied by blanket."
)

assert 1 <= len(text) <= 280, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
