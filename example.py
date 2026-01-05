"""Example usage of the :func:`sort` function.

This script demonstrates how to call ``sort`` with a sample package and
print the resulting stack classification.

Decision logic implemented by ``sort``:

    IF package is BOTH bulky AND heavy THEN
        RETURN "REJECTED"
    ELSE IF package is bulky OR heavy THEN
        RETURN "SPECIAL"
    ELSE
        RETURN "STANDARD"
"""

from sort_packages import sort


def main() -> None:
    """Classify a sample package and print the stack it should go to."""

    # Example package dimensions (centimeters) and mass (kilograms).
    width = 100
    height = 100
    length = 100
    mass = 10

    # Call the core sorting function to determine the appropriate stack.
    stack = sort(width, height, length, mass)

    # Possible values of ``stack`` are:
    # - "STANDARD": package is neither bulky nor heavy
    # - "SPECIAL":  package is bulky XOR heavy (one, but not both)
    # - "REJECTED": package is both bulky and heavy
    print(stack)


if __name__ == "__main__":
    main()