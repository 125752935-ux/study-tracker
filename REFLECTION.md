# Reflection

## What works
The app does all the required features: Listing tasks with an empty list 
message, creating a task with validation, showing a tasks details, showing a 404 
page for unknown pages and missing tasks, and keeping tasks after a restart. 
All 12 unit tests pass when i run python -m pytest -v. I am very proud of the 404
handling because i used curl to prove the status code since curl shows the real status 
code the server sends whereas a browser only shows the page. 

## What remains incomplete
I did not write automated tests for the Flask routes, so the form, the detail page,
the 404 pages and saving to the database were only checked using screenshots. I didn't
attempt the optional parts because I am quite stressed about upcoming exams. I am kicking
myself a bit that i didn't start this assignment sooner because I would've liked to spruce 
up the styling. 

## One difficulty I resolved
On my first test run, it failed with an ImportError. This is because the class was in a 
file inside .venv. pytest collected 0 tests. I learned it was a setup error and not a real
failing test. Another small thing that took me too long to figure out was that git couldn't 
find Cycle2_red.png since I used a capital C. I ended up asking a friend of mine for help 
who is in data science and he pointed out the mistake immediately. 

## What my tests do not establish
My tests only check the TaskValidator class, not the web pages or the database. As an example,
no test checks that a valid task is really saved or that an invalid form saves nothing. I only
checked these by hand with screenshots which is less reliable. 