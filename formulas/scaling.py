# scaling.py
"""
This file handles the calculation of the scaling parameter (S),
which adjusts the formula dynamically based on income levels (L).
"""

from parameters import SCALE_K


def s(level):
    """
    Function to calculate the scaling factor (S) based on the income level (L).

    Args:
        L (int): The income level (e.g., $50 increments).

    Returns:
        float: The scaling factor for the given level.
    """
    if level < 1:
        raise ValueError("Income level (L) must be greater than or equal to 1.")

    k = SCALE_K  # Scaling constant (adjustable via parameters)
    return 1 + k * level * level
