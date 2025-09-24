# history.py
"""
This file handles the tracking of history (h),
which records how many times each income level (level) has been reached.
History is now persisted in JSON files.
"""

from utils.data_manager import load_user_data, save_user_data

def h(user, level):
    """
    Retrieves the history count for a specific level of a user.

    Args:
        user (str): The username.
        level (int): The income level.

    Returns:
        int: The count of how many times this level has been reached.
    """
    data = load_user_data(user)
    levels = data.get("levels", {})
    if str(level) not in levels:
        raise KeyError(f"Level {level} not found for user {user}. Please update it first.")
    return levels[str(level)]["history"]

def update_h(user, level):
    """
    Updates the history count for a specific level of a user.

    Args:
        user (str): The username.
        level (int): The income level.
    """
    data = load_user_data(user)
    levels = data.setdefault("levels", {})

    if str(level) not in levels:
        levels[str(level)] = {"history": 0, "last_percentage": 0.0}

    levels[str(level)]["history"] += 1
    save_user_data(user, data)
