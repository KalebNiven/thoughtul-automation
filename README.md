# Thoughtful Automation – Package Sorting Challenge

## Problem Description

This project implements the core logic for a robotic arm in Thoughtful's robotic automation factory. The arm must decide which stack each package should be dispatched to based on its dimensions and mass.

For a package with dimensions `width`, `height`, `length` (in centimeters) and `mass` (in kilograms):

- **Volume** is computed as `width * height * length`.
- A package is **bulky** if:
  - Its volume is **greater than or equal to 1,000,000 cm³**, **or**
  - **Any** of its dimensions is **greater than or equal to 150 cm**.
- A package is **heavy** if its mass is **greater than or equal to 20 kg**.

Packages are dispatched to one of three stacks:

- **STANDARD** – Not bulky and not heavy.
- **SPECIAL** – Bulky *or* heavy (but not both).
- **REJECTED** – Both bulky and heavy.

The function `sort(width, height, length, mass)` returns the name of the correct stack as a string.

## Project Structure

- `sort_packages.py` – Contains the `sort(width, height, length, mass)` function that implements the sorting logic.
- `test_sort_packages.py` – Unit tests for the `sort` function using Python's built-in `unittest` framework.

## Requirements

- Python 3.8+ (any recent Python 3 version should work).

No external dependencies are required.

## Running the Tests

From the project directory (this folder), run:

```bash
python test_sort_packages.py
```

You should see output indicating that all tests have passed.

## Using the Function

In another Python file in the same directory, you can use the `sort` function like this:

```python
from sort_packages import sort

stack = sort(100, 100, 100, 10)
print(stack)  # e.g. "SPECIAL"
```

This example shows how to import and call the function to determine which stack a package should be dispatched to.
