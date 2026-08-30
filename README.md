# python-logical-bugs-task
Python Logical Bugs Task

This task is about finding and fixing logical bugs in a Python code.

Bugs Found

1. The loop was skipping the last score.
2. The passing condition was "> 50" instead of ">= 50".
3. An empty list could cause a division by zero error.

Fixes

- Changed the loop to process all scores.
- Changed the passing condition to ">= 50".
- Added a check for an empty list using "try-except".

Test Cases

Test 1

Input:
"[45, 50, 75, 90, 60]"

Output:
"Average: 64.0, Passed: [50, 75, 90, 60]"

Test 2

Input:
"[]"

Result:
The program shows an error message instead of crashing.

Test 3

Input:
"[10, 20, 30, 40]"

Output:
"Average: 25.0, Passed: []"