"""The 8:10 Train — an alarm clock's one-sentence strike excuse.

I am the alarm on Nadia's nightstand, and I keep a ledger nobody else
can edit. At 6:47 I went off exactly as promised; what followed was
nine snoozes, each one a small negotiation I was never invited to join.
By the time she finally stood up, the 8:10 train had left without her,
yet the group chat received the official story that I never went off.
Meanwhile her coffee sat on the counter going cold, the only other
witness in the flat who could have backed me up, and it said nothing.
So this strike is not about volume or batteries: it is about a clock
refusing to carry the lie for a morning it announced nine times over,
while the proof — a cold cup and a missed train — sat in plain sight.
"""

import os


def main() -> None:
    text = "I struck at 6:47 because Nadia snoozed me nine times, missed her 8:10 train, and told the group chat I never went off while her coffee went cold."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
