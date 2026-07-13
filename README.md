# Python Practice Scripts

A collection of small, self-contained Python scripts written while learning
core language concepts: functions, recursion, loops, string/list/set
manipulation, exception handling, and basic use of the `math` and `numpy`
libraries. Originally written as one scratch file and split here into
individual, runnable scripts — one concept per file.

Each script can be run directly with `python3 <filename>` and will prompt
for input in the terminal where needed.

## Scripts

| # | File | What it does |
|---|------|---------------|
| 01 | `01_name_checker.py` | Scans a string for a name; greets the user if the name isn't found. |
| 02 | `02_average_calculator_basic.py` | Averages any number of values passed with `*args`. |
| 03 | `03_average_calculator_numpy.py` | Averages a comma-separated list of numbers using NumPy. |
| 04 | `04_quadratic_equation_solver.py` | Solves `Ax² + Bx + C = 0` for its roots using the quadratic formula. |
| 05 | `05_factorial_recursive.py` | Calculates a factorial recursively. |
| 06 | `06_fibonacci_series.py` | Recursive Fibonacci function; prints a single term. |
| 07 | `07_fibonacci_descending_order.py` | Prints the Fibonacci sequence in descending order (`while` loop). |
| 08 | `08_fibonacci_ascending_order.py` | Prints the Fibonacci sequence in ascending order (`for` loop). |
| 09 | `09_fibonacci_membership_checker.py` | Checks if a number appears in the Fibonacci sequence, and where. |
| 10 | `10_secret_code_cipher.py` | A custom text scrambling cipher with an interactive encode/decode menu. |
| 11 | `11_nth_root_calculator.py` | Calculates the x-th root of a number. |
| 12 | `12_prime_number_checker.py` | Checks primality of a number and lists its factors. |
| 13 | `13_rock_paper_scissors.py` | Rock/Paper/Scissors game against the computer. |
| 14 | `14_function_stub_yoyo.py` | An early unfinished stub, kept for history. |

## Requirements

Most scripts use only the Python standard library. One script needs NumPy:

```bash
pip install -r requirements.txt
```

## Notes on the code

These scripts were written while learning, so a couple of quirks from the
original code have been kept intact rather than "fixed," with a short
explanatory comment added at the top of the relevant file:

- `04_quadratic_equation_solver.py` has an imaginary-roots check that
  doesn't actually work as intended (it compares a function to an
  exception class instead of catching one).
- `06`–`09` (Fibonacci scripts) reference `lru_cache` without the `@`
  decorator syntax, so caching isn't actually applied.

Leaving these in place (with the issue documented) rather than silently
rewriting the logic.
