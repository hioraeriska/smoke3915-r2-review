import os

REVIEW = (
    "BEEP. One star: your lasagna smoked at 7:13, I evacuated the floor, "
    "and your roommate now keeps the stove knobs in a labeled drawer."
)


def main():
    # Gate: one UTF-8 line of 1-180 characters, not only whitespace.
    # Detector voice, one-star review, irreversible stove-knob custody.
    assert 1 <= len(REVIEW) <= 180 and REVIEW.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
