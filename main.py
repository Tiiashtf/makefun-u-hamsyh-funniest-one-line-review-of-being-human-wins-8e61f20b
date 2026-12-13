"""Write a one-line product review of being human to /output/entry.txt."""

import os

REVIEW = (
    "Support won't refund me and calls waking at 3 a.m. to relive a 2014 "
    "typo a feature; both stars are for snacks \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    # Gate guard: one sentence, at most 25 words, 1-180 characters total.
    assert len(REVIEW.split()) <= 25
    assert 1 <= len(REVIEW) + 1 <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
