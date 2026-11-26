#Development Log

#Cycle 1 – Title is required ([25/11/26])

1. **Requirement:** A title is required. Example: title "" with subject "Maths"
   should return the error "Title is required."
2. **New test:** `test_empty_title_is_invalid`. It should fail because the
   `validate` stub always returns an empty list, so no rule exists yet.
3. **Failing result:** `AssertionError: assert [] == ['Title is required.']`.
   Expected `['Title is required.']`, actual `[]`. The failure is caused by the
   missing rule, not a setup error (pytest collected both tests).
   ![Cycle 1 red](evidence/cycle1_red.png)
4. **Change made:** (fill in after green)
5. **Passing result:** (fill in after green)
6. **Refactoring:** (fill in after green)

Note: `test_valid_task_has_no_errors` passed before any rules existed.
It is a baseline check, not a test-first cycle.