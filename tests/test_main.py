from src.main import Card, normalize_answer, check_answer, score_session, feedback

def test_normalize_answer():
    assert normalize_answer("  PARIS ") == "paris"
    assert normalize_answer("a   b") == "a b"
    assert normalize_answer("   ") == ""

def test_check_answer():
    assert check_answer("Paris", "paris") is True
    assert check_answer("a b", "a    b") is True
    assert check_answer("4", "5") is False

def test_score_session():
    cards = [Card("q1", "a"), Card("q2", "b"), Card("q3", "c")]
    assert score_session(cards, ["a", "x", "c"]) == 2

def test_feedback():
    assert feedback(9, 10) == "Excellent"
    assert feedback(7, 10) == "Good"
    assert feedback(5, 10) == "Keep practicing"
    assert feedback(1, 10) == "Try again"
