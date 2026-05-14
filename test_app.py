import pytest
from app import QUESTIONS, PASS_SCORE, TIME_LIMIT, show_results


# ── Data integrity tests ──────────────────────────────────────────────────────

class TestQuestionData:
    def test_all_categories_present(self):
        expected = {"Science", "Geography", "General Knowledge"}
        assert set(QUESTIONS.keys()) == expected

    def test_each_category_has_three_questions(self):
        for category, questions in QUESTIONS.items():
            assert len(questions) == 3, f"{category} should have 3 questions"

    def test_every_question_has_required_fields(self):
        for category, questions in QUESTIONS.items():
            for q in questions:
                assert "question" in q, f"Missing 'question' in {category}"
                assert "options" in q,  f"Missing 'options' in {category}"
                assert "answer" in q,   f"Missing 'answer' in {category}"

    def test_every_answer_is_valid_option(self):
        valid = {"A", "B", "C", "D"}
        for category, questions in QUESTIONS.items():
            for q in questions:
                assert q["answer"] in valid, (
                    f"Invalid answer '{q['answer']}' in {category}"
                )

    def test_every_question_has_four_options(self):
        for category, questions in QUESTIONS.items():
            for q in questions:
                assert len(q["options"]) == 4, (
                    f"Expected 4 options in question: {q['question']}"
                )


# ── Config / constants tests ──────────────────────────────────────────────────

class TestConfig:
    def test_pass_score_is_reasonable(self):
        assert 0 < PASS_SCORE <= 100

    def test_time_limit_is_positive(self):
        assert TIME_LIMIT > 0


# ── Scoring logic tests ───────────────────────────────────────────────────────

class TestScoring:
    def test_perfect_score_is_pass(self, capsys):
        pct = show_results(3, 3, 0, "Science")
        assert pct == 100.0

    def test_zero_score_is_fail(self, capsys):
        pct = show_results(0, 3, 0, "Geography")
        assert pct == 0.0

    def test_score_at_pass_threshold(self, capsys):
        # 2/3 = 66.6% which is >= 60% → should pass
        pct = show_results(2, 3, 0, "General Knowledge")
        assert pct >= PASS_SCORE

    def test_score_below_pass_threshold(self, capsys):
        # 1/3 = 33.3% which is < 60% → should fail
        pct = show_results(1, 3, 0, "Science")
        assert pct < PASS_SCORE

    def test_percentage_calculation(self, capsys):
        pct = show_results(2, 4, 0, "Geography")
        assert pct == 50.0


# ── Output / display tests ────────────────────────────────────────────────────

class TestOutput:
    def test_results_output_contains_score(self, capsys):
        show_results(3, 3, 0, "Science")
        captured = capsys.readouterr()
        assert "3/3" in captured.out

    def test_results_output_contains_category(self, capsys):
        show_results(2, 3, 1, "Geography")
        captured = capsys.readouterr()
        assert "Geography" in captured.out

    def test_pass_message_shown_on_pass(self, capsys):
        show_results(3, 3, 0, "Science")
        captured = capsys.readouterr()
        assert "PASS" in captured.out

    def test_fail_message_shown_on_fail(self, capsys):
        show_results(0, 3, 0, "Science")
        captured = capsys.readouterr()
        assert "FAIL" in captured.out

    def test_timeout_count_shown_in_results(self, capsys):
        show_results(1, 3, 2, "General Knowledge")
        captured = capsys.readouterr()
        assert "2" in captured.out
