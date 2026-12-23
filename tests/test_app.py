import pytest

from app.core.text import normalize_question


def test_app_package_can_be_imported():
    import app

    assert app is not None


def test_normalize_question_removes_extra_whitespace():
    result = normalize_question("  What is AI?  ")

    assert result == "What is AI?"


def test_normalize_question_rejects_empty_string():
    with pytest.raises(ValueError):
        normalize_question("   ")
