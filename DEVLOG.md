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
4. **Change made:** I added an if that checks whether title is an empty string 
and if it is the method returns a list containing "Title is required".
5. **Passing result:** Both tests test_valid_task_has_no_errors and 
test_empty_title_is_invalid passed. I reran the whole suite using python -m pytest -v. 
6. **Refactoring:** I did not refactor because I checked if anything was repeated and whether anything was unclear. 
For example in validator.py, there is only one rule so theres nothing repeated to combine. 

Note: `test_valid_task_has_no_errors` passed before any rules existed.
It is a baseline check, not a test-first cycle.