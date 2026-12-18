"""What the smart fridge posts to the family group chat at 2 AM.

The scene: somebody has opened the door for the fourth time tonight.
Drafts I compared before choosing:
1. "Family update: this is the fourth 2 AM visit, so the leftovers
   have started charging rent." - rent is funny, but the fridge
   sounds like a landlord, not a tired appliance.
2. "Good news: someone has opened me four times since 2 AM and
   still found no new groceries." - the fake cheer works; the tail
   explains the joke instead of ending on it.
3. "2 AM, fourth visit: the cheese would like to know if this is a
   relationship now." - quotable and warm, though the fridge itself
   disappears behind the cheese.
4. "Fourth opening tonight: at this point I am not a fridge, I am
   a nightlight with snacks." - strong identity gag; "snacks" is a
   little generic for a family fridge at 2 AM.
5. The winner merges the two best instincts: the fridge demotes
   itself to a nightlight, and the cheese makes the demotion
   concrete. It reads exactly like a message a family would
   screenshot, and it stays squeaky clean.

Revision pass: "happens to contain cheese" beat "with cheese
inside" on rhythm - the shrug in "happens to" is the fridge
giving up on dignity, which is the family-chat voice. I also
confirmed the line never names who opened the door; the whole
family knows, and that restraint is part of the comedy.
"""

import os
from pathlib import Path

LINE = (
    "Fourth visit since 2 AM: I'm no longer a fridge, I'm a "
    "nightlight that happens to contain cheese."
)


def main() -> None:
    assert LINE.strip() == LINE, "no surrounding whitespace"
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert 1 <= len(LINE) <= 180, f"{len(LINE)} chars outside the gate"

    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
