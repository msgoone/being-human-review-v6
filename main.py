"""Being human, reviewed as a subscription nobody can cancel.

Childhood is the free trial; adulthood is where the recurring charges
start. Running this module writes the one-sentence review, star rating
included, to /output/entry.txt.
"""

import os

REVIEW = (
    "Free trial ended at 18; rent, taxes and laundry now auto-renew "
    "monthly and the cancel button is decorative ★★☆☆☆"
)


def main() -> None:
    # One sentence, stars last: the review is the whole deliverable.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
