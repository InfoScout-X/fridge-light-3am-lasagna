"""Your Fridge Light Saw Everything at 3 A.M.

The light names the leftover (labeled lasagna), the excuse
(quality control), and who gets blamed at breakfast (the dog).
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
Revised: the dog asleep on his feet acquits the breakfast accused.
"""

import os

TEXT = "3 a.m.: I lit him eating your labeled lasagna, whispering 'quality control'; at breakfast he'll blame the dog, who slept through it on his feet."


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
