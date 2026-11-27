# Development Log

## Cycle 1 – Title is required (25/11/26)

1. **Requirement:** The rule that this tested was title required. The method takes the 
title first and then the subject. My input was title "" and subject "Maths"
and the expected output is ["Title is required."]

2. **New test:** This test is called `test_empty_title_is_invalid`. The input i used was a
title of "" (an empty string) and a subject again of "Maths". This in turn guaranteed a fail
because the stub returned an empty list ([]). This fails because it doesn't match the expected 
["Title is required."] since there was no title rule. 

3. **Failing result:** The main error line is "AssertionError: assert [] == ['Title is required.']"
One test failed and one passed. The expected value was ['Title is required.'], which i wrote in the test and the
actual value was [] , which is what the stub returned. This was a real failure and not a setup problem because pytest
collected 2 tests, unlike my first attempt where it collected 0 items and it came up with an ImportError.
   ![Cycle 1 red](evidence/cycle1_red.png)

4. **Change made:** I added an if that checks whether title is an empty string 
and if it is the method returns a list containing "Title is required.".

5. **Passing result:** Both tests test_valid_task_has_no_errors and 
test_empty_title_is_invalid passed. I reran the whole suite using python -m pytest -v. 
![Cycle 1 green](evidence/cycle1_green.png)

6. **Refactoring:** I did not refactor because I checked if anything was repeated and whether anything was unclear. 
For example in validator.py, there is only one rule so theres nothing repeated to combine. I left the v=TaskValidator() lines
because its only one short line that is repeated twice. 


**What this cycle established:** This cycle established two things. First is an empty title is rejected with the correct 
message. Before cycle 1, nothing checked this, now validate("","Maths") returned ["Title is required."] and a test 
checks it every time I run the suite. Second is that the test works. Since I saw it fail first then pass as green, i now
know the test can detect when the rule is missing. A test that had always passed wouldnt prove that. 

## Cycle 2- Title of only spaces is rejected (26/11/26)

1. **Requirement:** A title made of only spaces should be invalid. My input was a title of "   " and a subject of "Maths", 
and I expect  ["Title is required."]

2. **New Test:** The test is called 'test_spaces_only_title_is_invalid'.It should fail because my code only checks 'title ==""
 and "   " is not equal to ""', so validate returns []. 

3. **Failing result:** The error was 'AssertionError: assert[] == ['Title is required.'] The expected value was ['Title is required.'] 
and the actual value was [], because "   " is not equal to "". It was a real failure not a setup problem because 
pytest collected 3 tests and the other 2 still passed.
![Cycle 2 red](evidence/cycle2_red.png)

4. **Change made:** I changed 'if title == "":' to if title.strip() == "":. This removes spaces from the start and end of the title, 
so a title of only spaces becomes "" and is rejected. 

5. **Passing result:** I reran the whole suite with python -m pytest -v and all 3 tests passed.
![Cycle 2 green](evidence/cycle2_green.png)

6. **Refactoring** 'v = TaskValidator' was repeated 3 times, so I moved it into a pytest fixture. The setup is written once instead 
of three times and pytest still gives each test its own new validator, so the test stays independent. I reran the suite and all 3
tests still passed, so nothing broke thankfully. 
![Cycle 2 refactor](evidence/cycle2_refactor.png)

**What this cycle established:** Now, a title of only spaces is rejected with the error "Title is required.", not just a completely 
empty title. The test failed first because my code only checked for an exactly empty string ("") which showed the test could detect 
the missing rule. After the refactor, all 3 tests still passed, so moving the setup into a fixture did not change any results.


**Note:** There are two "Cycle 2 RED" commits. The first "Cycle 2 RED" commits the failing test and items 1-3. The red screenshot was missing from it 
because I named the file Cycle2_red.png with a capital C, so git couldn't find it. The second "Cycle 2 RED" commit adds the screenshot and my fix to 
number two (New Test). 

## Cycle 3- Subject is required

1. **Requirement:** The subject is required. My input was a title of "Essay" and a subject of "", 
and I expect ["Subject is required."]

2. **New Test:** The test is called test_empty_subject_is_invalid. It should fail because my code has no subject rule yet. The title 
"Essay" is valid so validate returns [] which does not match the expected error. 

3. **Failing result:** The error was 'AssertionError: assert [] == ["Subject is required."]'. The expected value was ["Subject is required."]
and the actual value was [], because there is no subject rule. It was a real failure and not a setup problem, because pytest collected 4 tests
and the other 3 still passed. 
![Cycle 3 red](evidence/cycle3_red.png)

4. **Change made:** I added a check after the title check: if subject is empty after .strip(), the method returns ["Subject is required."].
I put it after the title check so that title errors are reported first.

5. **Passing result:** I reran the whole suite with python -m pytest -v and all 4 tests passed.
![Cycle 3 green](evidence/cycle3_green.png)

6. **Refactoring:** I did not refactor because the title and subject checks look similar, but each one checks a different field and returns 
a different error message, so combining them would make the code harder to read. The test setup is already shared using the fixture from Cycle 2.


**What this cycle established:** An empty subject is now rejected with the error ["Subject is required."]. The test failed first because there was
no subject rule, which showed the test could detect it was missing. Since i put the subject check after the title check, a missing title is still 
reported first. All 4 tests passed after the change, so the earlier title rules still work. 

## Cycle 4- Title is at most 50 characters

1. **Requirements:** A title can be at most 50 characters. My input was a title of 51 letters and the subject "Maths", and I expect 
["Title must be 50 characters or fewer."]

2. **New test:** 'Test_title_of_51_chars_is_invalid' should fail because there is no length rule so validate returns [].
I also added 'Test_title_of_exactly_50_chars_is_valid' which i expect to pass straight away because 50 characters is allowed. It is a boundary test not a red test. 

3. **Failing results:** The error was 'AssertionError: assert [] == ['Title must be 50 characters or fewer.'].
The expected value was ['Title must be 50 characters or fewer.'] and the actual value was [], because there is no length rule. It was a real failure not a setup problem
since pytest collected 6 tests and the other 5 passed, including the 50 character boundary test. 
![Cycle 4 red](evidence/cycle4_red.png)

4. **Change made:** I added a check after the required-title check: if the length of the stripped title is more than 50, it returns ["Title must be 50 characters or fewer."].
I used '> 50' so that exactly 50 is still allowed. 

5. **Passing result:** I reran the whole suite with python -m pytest -v and all 6 tests passed, including 
the 50 character boundary test.
![Cycle 4 green](evidence/cycle4_green.png)

6. **Refactoring:** 'title.strip()' was written 2 times, so i stripped title and subject once at the start of the method and used the results in each check.
I reran the suite and all 6 tests still passed, so the behaviour didn't change.
![Cycle 4 refactor](evidence/cycle4_refactor.png)

**What this cycle established:** A title longer than 50 characters is now rejected and a title of exactly 50 is still accepted, so the limit is in the right place.
The length check comes after the required title check and before the subject check as the spec requires. 

## Additional tests (27/11/26)
I added 6 tests for surrounding whitespace, error priority and the optional description. They all passed the first time I ran them because my existing rules
already handled these cases, so they are regression tests, not test-first cycles. They protect these behaviours if the code changes later.
![Regression tests](evidence/regression_tests.png)
