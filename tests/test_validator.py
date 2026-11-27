import pytest
from validator import TaskValidator


@pytest.fixture
def v():
    return TaskValidator()

def test_valid_task_has_no_errors(v):
    assert v.validate("Read chapter 3", "Maths") == []

def test_empty_title_is_invalid(v):
    assert v.validate("", "Maths") == ["Title is required."]


# Cycle 2: a title of only spaces is invalid
def test_spaces_only_title_is_invalid(v):
    assert v.validate("   ", "Maths") == ["Title is required."]

#Cycle 3: Subject is required
def test_empty_subject_is_invalid(v):
    assert v.validate("Essay", "") == ["Subject is required."]

#Cycle 4: title is at most 50 characters
def test_title_of_51_chars_is_invalid(v):
    assert v.validate("a" * 51, "Maths") == ["Title must be 50 characters or fewer."]

def test_title_of_exactly_50_chars_is_valid(v):
    assert v.validate("a" * 50, "Maths") == []


# Additional tests (regression) – expected to pass with the existing rules

def test_surrounding_whitespace_is_accepted(v):
    assert v.validate("  Essay  ", "  Maths  ") == []


def test_50_chars_plus_surrounding_spaces_is_valid(v):
    assert v.validate("  " + "a" * 50 + "  ", "Maths") == []


def test_empty_subject_with_spaces_is_invalid(v):
    assert v.validate("Essay", "   ") == ["Subject is required."]


def test_both_missing_reports_title_error_first(v):
    assert v.validate("", "") == ["Title is required."]


def test_long_title_and_empty_subject_reports_length_error(v):
    assert v.validate("a" * 51, "") == ["Title must be 50 characters or fewer."]


def test_description_is_optional(v):
    assert v.validate("Essay", "Maths", "") == []