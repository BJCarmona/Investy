# data_manager.py
"""
This file handles all data loading and saving operations for user JSON files.
It provides utility functions to centralize data management.
"""

import json
import os

# Directory for user JSON files
USERS_DIR = "users"

def load_user_data(user):
    """
    Loads user data from the corresponding JSON file.

    Args:
        user (str): The username (e.g., "bernardo").

    Returns:
        dict: The user's data.
    """
    file_path = os.path.join(USERS_DIR, f"{user}.json")
    # Ensure base directory exists
    os.makedirs(USERS_DIR, exist_ok=True)
    # Auto-create a minimal user file if missing
    if not os.path.exists(file_path):
        data = {"levels": {}}
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
        return data

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

def save_user_data(user, data):
    """
    Saves user data to the corresponding JSON file.

    Args:
        user (str): The username.
        data (dict): The user's data to save.
    """
    file_path = os.path.join(USERS_DIR, f"{user}.json")
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
