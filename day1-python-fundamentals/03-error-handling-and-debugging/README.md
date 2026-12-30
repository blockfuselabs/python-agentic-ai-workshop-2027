# Module 1.3: Error Handling & Debugging

- **Duration:** 90 minutes (20 min instructor walkthrough + 70 min hands-on debugging)
- **Prerequisite:** Modules 1.1 and 1.2

## Learning Objectives

By the end of this module, you will be able to:

1. Read Python tracebacks from the bottom line up to locate the real cause of a crash.
2. Catch specific exceptions (`ValueError`, `ZeroDivisionError`, `KeyError`) instead of bare `except:`.
3. Fix off-by-one logic bugs and defend against messy real-world input data.

## Scenario: Debugging a Workshop Assessment Grader

Another developer wrote [`starter/buggy_grades.py`](starter/buggy_grades.py) to calculate participant assessment averages and letter grades from raw text input, but the script has **five bugs** causing crashes and wrong results.

## Your Tasks

Run `pytest` against the starter code first so you can read the real tracebacks and failing assertions:

```bash
WORKSHOP_MODE=starter pytest day1-python-fundamentals/03-error-handling-and-debugging
```

Then open [`starter/buggy_grades.py`](starter/buggy_grades.py) and fix all five bugs:

1. **`parse_score(raw_value)`:** Safely convert string or numeric values to `float`, reject values outside `0` to `100` (inclusive), and return `None` instead of crashing on invalid text such as `"N/A"`.
2. **`average_score(scores)`:** Avoid `ZeroDivisionError` when the list is empty (return `0.0`), and round to 2 decimal places.
3. **`letter_grade(score)`:** Fix the boundary condition bug so exact thresholds pass (`>= 90` is `"A"`, `>= 80` is `"B"`, `>= 70` is `"C"`, `>= 60` is `"D"`, below `60` is `"F"`).
4. **`summarize_student(record)`:** Avoid `KeyError` when `"scores"` is missing from a student dictionary, ignore invalid score entries using `parse_score`, and return `{"name": ..., "valid_count": ..., "average": ..., "grade": ...}`.
5. **`parse_grade_lines(lines)`:** Parse lines formatted as `"Name,85,90,78"`, skip blank lines or malformed rows without crashing, and return a list of student summaries.

## Check Your Work

Re-run until every test passes:

```bash
WORKSHOP_MODE=starter pytest day1-python-fundamentals/03-error-handling-and-debugging
```

Compare your debugging approach with [`solution/buggy_grades.py`](solution/buggy_grades.py).
