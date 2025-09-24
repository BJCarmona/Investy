# level_calculator.py
"""
This file provides utilities to calculate levels based on earned money.
"""

import math

def calculate_level(amount):
    """
    Calculates the level based on the given amount of money using logarithmic grouping (base 2), rounded.

    Args:
        amount (float): The amount of money earned.

    Returns:
        int: The corresponding level.
    """
    if amount < 32:
        return 0

    # Use floor-based grouping with a +1 offset so level 1 covers [32, 64)
    # level = 1 + floor(log2(amount/32))
    return 1 + int(math.log2(amount / 32))
