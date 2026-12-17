"""Grandma has discovered the send button — fourteen times — and she has notes."""

import os
from pathlib import Path


class GrandmaText:
    """One message, typed with one finger, sent with total confidence."""

    def __init__(self):
        # Three beats: announcement, fourteen sends, soup deadline.
        self.parts = [
            "THIS IS GRANDMA.",
            "I PRESSED SEND 14 TIMES SO YOU'D FEEL IMPORTANT.",
            "NOW COME EAT, THE SOUP'S GETTING COLD.",
        ]

    def render(self):
        return " ".join(self.parts)


def deliver(message):
    """Deliver Grandma's message to entry.txt — once is plenty, here."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target:
        target = "/output" if Path("/output").is_dir() else "output"
    folder = Path(target)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver(GrandmaText().render())
