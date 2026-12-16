"""2 A.M. Bank Text: One Liner - make.fun entry.

Writes the entry text to /output/entry.txt (gate: 179 characters).

The text has to sound like a bank balance that has seen too much.
Personifying the balance, naming the absurd 2 a.m. purchase, and
deferring the conversation to the morning gives it a voice.
"""
import os

# Rationale for this exact wording:
# - "Hi, it's your balance" personifies the account, so the
#   message reads as a concerned friend rather than an alert.
# - The 2 a.m. kayak is specific and indefensible, which is
#   funnier than a vague large purchase would be.
# - The fourth-floor flat supplies the logistics objection: the
#   kayak has nowhere to live even if it were wanted.
# - Short declarative sentences mimic a real text thread and
#   let each new fact land as its own small blow.
# - "We need to talk about this in the morning" defers judgment
#   with parental calm, the tone that makes it sting.
# - Every word earns its place against the tight 179-character
#   gate, so nothing decorative survives the cut.
LINE = "Hi, it's your balance. At 2 a.m. you bought a kayak. You live in a fourth-floor flat. We need to talk about this in the morning."
GATE = 179


def write_entry(line, out_dir):
    """Validate the entry against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the gate")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
