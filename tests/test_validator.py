from validator import TaskValidator

def test_valid_task_has_no_errors():
    v = TaskValidator()
    assert v.validate("Read chapter 3", "Maths") == []

def test_empty_title_is_invalid():
    v = TaskValidator()
    assert v.validate("", "Maths") == ["Title is required."]


# Cycle 2: a title of only spaces is invalid
def test_spaces_only_title_is_invalid():
    v = TaskValidator()
    assert v.validate("   ", "Maths") == ["Title is required."]