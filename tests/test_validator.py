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

def test_title_of_50_chars_is_invalid(v):
    assert v.validate("a" * 50, "Maths") == []