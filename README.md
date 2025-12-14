# 12 - Mini Create-like Program (Flashcard Scorer)

Goal: integrate CSP fundamentals in one small, testable program.

## What to do

- Implement the required functions in `src/main.py`.
- Run `pytest -q` until passing.
- Complete `reflection.md` (teacher may grade this manually).
- Optional: expand the program for creativity (not graded by tests).

## How to run

- Run tests locally:

```bash
pytest -q
```

## What you should implement

- `normalize_answer(s: str) -> str`
- `check_answer(correct: str, user: str) -> bool`
- `score_session(cards: list[Card], responses: list[str]) -> int`
- `feedback(score: int, total: int) -> str`

