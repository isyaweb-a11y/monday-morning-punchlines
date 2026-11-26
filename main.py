"""Monday Morning Punchlines entry.

Writes a single original one-line Monday joke to /output/entry.txt.

The joke: the weekend is reframed as a free trial and Monday as the
subscription renewing itself — a fresh metaphor with a twist, not a
complaint about alarms or coffee. It lands in one breath and says in
few words what every Monday worker feels.
"""

import os

JOKE = "My weekend was a free trial; Monday is the subscription renewing itself."


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    text = JOKE.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        raise ValueError("entry text fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
