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
