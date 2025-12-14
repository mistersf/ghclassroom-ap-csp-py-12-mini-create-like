"""Assignment 12: Mini Create-like Program (Flashcard Scorer)

This is intentionally "Create-task-ish":
- You use a list (cards/responses)
- You write your own procedures (functions)
- You use selection (if/else)
- You use iteration (loop through cards)

You'll implement the required functions below.
Optional: expand the program in the __main__ section.
"""

from dataclasses import dataclass

@dataclass
class Card:
    question: str
    answer: str

def normalize_answer(s: str) -> str:
    """Normalize an answer for comparison.

    Rules:
    - strip whitespace at ends
    - make lowercase
    - collapse internal whitespace to single spaces
    """
    # TODO
    raise NotImplementedError


def check_answer(correct: str, user: str) -> bool:
    """Return True if user matches correct after normalization."""
    # TODO
    raise NotImplementedError


def score_session(cards: list[Card], responses: list[str]) -> int:
    """Return number correct.

    Assume len(responses) == len(cards).
    """
    # TODO
    raise NotImplementedError


def feedback(score: int, total: int) -> str:
    """Return a short feedback message based on percent correct.

    - >= 90%: "Excellent"
    - >= 70%: "Good"
    - >= 50%: "Keep practicing"
    - else:   "Try again"
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    # Optional: make this interactive if you want (not required by tests).
    cards = [
        Card("2+2", "4"),
        Card("Capital of France", "Paris"),
    ]
    responses = ["4", "paris"]
    sc = score_session(cards, responses)
    print(sc, "/", len(cards))
    print(feedback(sc, len(cards)))
