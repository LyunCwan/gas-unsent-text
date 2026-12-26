"""One Sentence: The Text Message You Wish You Had Sent entry.

Writes one unsent text to /output/entry.txt: a concrete voicemail,
a kitchen, and the call that never got made.
"""
import os

MESSAGE = (
    "I kept your last voicemail about the tomatoes, Dad, and I still "
    "play it in the kitchen \u2014 I just never worked out how to "
    "call back after that."
)


def main() -> None:
    # Gate: 1..240 characters, one sentence.
    assert 1 <= len(MESSAGE) <= 240, len(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
