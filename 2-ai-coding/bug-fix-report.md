# AI Coding: Python Debugging and Error Correction

## 1. Objective

To demonstrate how an AI coding assistant can help identify a Python error, explain its root cause, and suggest a correction.

## 2. Buggy Code

```python
def calculate_no_show_rate(no_shows, total_appointments):
    return no_shows / total_appointments * 100

print(calculate_no_show_rate(20, 0))
```

## 3. Problem Identified

The function attempts to divide by zero when the total number of appointments is zero.

This causes a `ZeroDivisionError`.

## 4. Root Cause

The function does not validate the input before performing division.

The denominator must be greater than zero for the calculation to work.

## 5. Corrected Code

```python
def calculate_no_show_rate(no_shows, total_appointments):
    if total_appointments <= 0:
        return 0.0

    if no_shows < 0 or no_shows > total_appointments:
        raise ValueError("Invalid appointment counts")

    return (no_shows / total_appointments) * 100


print(calculate_no_show_rate(20, 100))
```

## 6. Expected Output

```text
20.0
```

## 7. Test Cases

| Input | Expected behaviour |
|---|---|
| 20 no-shows, 100 appointments | Returns 20.0 |
| 0 no-shows, 100 appointments | Returns 0.0 |
| 20 no-shows, 0 appointments | Returns 0.0 |
| 120 no-shows, 100 appointments | Raises ValueError |

## 8. What I Learned

- Input validation is important in programming.
- Division by zero can cause runtime errors.
- AI can help explain the cause of programming errors.
- Test cases help verify whether a correction works.
- Understanding a solution is more important than blindly copying it.

## 9. Conclusion

This exercise demonstrates how AI-assisted debugging can support programming education. It shows the importance of identifying the root cause, correcting the code, and checking the result with test cases.

**Evidence note:** This is a standalone debugging demonstration. It is not a verified modification to the Clinic Appointment No-Show Analyzer project.