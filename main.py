"""Entry program: the household Wi-Fi outage ritual.

When the connection dies, modern people revert to ceremony — gathered by the
router, phones raised to the sky as if the signal were a debt collector. The
program writes that one sentence to entry.txt in the output directory.
"""

import os

SENTENCE = (
    "Wi-Fi is down, so we have begun the ancient ritual: standing by the "
    "router, holding our phones to the sky like the signal owes us money."
)


def deliver() -> None:
    assert len(SENTENCE) <= 240, "one sentence, within the limit"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(SENTENCE + "\n")


if __name__ == "__main__":
    deliver()
