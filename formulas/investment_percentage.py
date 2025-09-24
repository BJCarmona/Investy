# investment_percentage.py
"""
This file handles the calculation of the investment percentage (P),
based on income levels (level) and history (H).
"""

import math
from formulas.scaling import s
from formulas.history import h, update_h
from utils.data_manager import load_user_data, save_user_data
from parameters import HIST_T, HIST_K


def _compute_percentage(level, history_count, t, k):
    # Calculate the history term using sigmoid
    history_term = 1 / (1 + math.exp(k * (history_count - t)))

    # Calculate the scaling term
    scaling_term = 1 / s(level)

    # Calculate the offset term
    offset_term = (s(level) - 1) / s(level)

    # Final investment percentage
    return (history_term * scaling_term) + offset_term


def percentage_level(user, level, t=None, k=None):
    """
    Function to calculate the investment percentage (P) for a given level (level).

    Args:
        user (str): The username.
        level (int): The income level (e.g., $50 increments).
        t (int|None): Threshold for history impact; None uses parameters.HIST_T.
        k (float|None): Steepness of the sigmoid curve; None uses parameters.HIST_K.

    Returns:
        float: The investment percentage for the given level.
    """
    if level < 1:
        raise ValueError("Income level (level) must be greater than 0.")

    # Resolve parameters
    if t is None:
        t = HIST_T
    if k is None:
        k = HIST_K

    # Update history for the level
    update_h(user, level)

    # Compute investment percentage using updated history
    percentage = _compute_percentage(level, h(user, level), t, k)

    # Update the last percentage for the level in the user's data
    data = load_user_data(user)
    data["levels"][str(level)]["last_percentage"] = percentage
    save_user_data(user, data)

    return percentage


def percentage_level_preview(user, level, t=None, k=None):
    """
    Non-mutating version of percentage calculation for analytics/previews.
    Does not update history or write last_percentage.
    Missing levels are treated as history=0.
    """
    if level < 1:
        raise ValueError("Income level (level) must be greater than 0.")

    # Resolve parameters
    if t is None:
        t = HIST_T
    if k is None:
        k = HIST_K

    data = load_user_data(user)
    levels = data.get("levels", {})
    history_count = levels.get(str(level), {}).get("history", 0)
    return _compute_percentage(level, history_count, t, k)
