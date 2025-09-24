# simulation.py
"""
Simulate the behavior of spending and investment percentages over time
based on a fixed monthly income, investment growth rate, and duration.
Adds CLI flags for user, income, years, rate, and parameter profiles.
"""

import json
import os
import argparse
from formulas.investment_percentage import percentage_level
from utils.level_calculator import calculate_level
#from utils.data_manager import load_user_data, save_user_data
import parameters

# Constants for simulation
BASE_INCOME = 14000  # Base monthly income in dollars
INVESTMENT_RATE = 0.02  # Monthly investment growth rate (2%)
DURATION_YEARS = 2  # Simulation duration in years
USER = "simulation_user"  # User file for simulation
USERS_DIR = "users"

def parse_args():
    parser = argparse.ArgumentParser(description="Run an Investy simulation")
    parser.add_argument("--user", "-u", type=str, default=USER, help="Username to use for simulation")
    parser.add_argument("--income", "-i", type=float, default=BASE_INCOME, help="Base monthly income")
    parser.add_argument("--years", "-y", type=int, default=DURATION_YEARS, help="Duration in years")
    parser.add_argument("--rate", "-r", type=float, default=INVESTMENT_RATE, help="Monthly investment growth rate (e.g., 0.02)")
    parser.add_argument("--profile", choices=["conservative", "moderate", "aggressive"], help="Parameter preset")
    parser.add_argument("--t", type=int, help="History threshold override")
    parser.add_argument("--hist-k", type=float, help="History sigmoid steepness override")
    parser.add_argument("--scale-k", type=float, help="Scaling factor override for s(level)")
    return parser.parse_args()


def run_simulation(args):
    """
    Run the simulation to observe changes in spending and investment percentages.
    """
    total_investment = 0  # Track total investment
    total_spending = 0  # Track total spending
    monthly_income = args.income  # Monthly income remains constant in this model

    for month in range(1, args.years * 12 + 1):
        # Calculate the level for the current income
        current_level = calculate_level(monthly_income)

        # Calculate the weighted mean investment percentage
        total_range = 0
        weighted_sum = 0
        for level in range(1, current_level + 1):
            percentage = percentage_level(args.user, level)
            lower_bound = 32 * (2 ** (level - 1))  # Lower bound of the level
            upper_bound = 32 * (2 ** level)  # Upper bound of the level
            level_range = min(monthly_income, upper_bound) - lower_bound
            if level_range > 0:
                total_range += level_range
                weighted_sum += percentage * level_range

        mean_percentage = weighted_sum / total_range if total_range > 0 else 0

        # Calculate spending and investment for the month
        investment = monthly_income * mean_percentage
        spending = monthly_income - investment

        # Update totals
        total_investment += investment
        total_spending += spending

        # Simulate investment growth (returns stay in the portfolio)
        total_investment *= (1 + args.rate)

        # Keep income fixed; returns are not added to income
        monthly_income = args.income

        # Print results for the current month
        print(
            f"Month {month:4}: "
            f"Income: ${monthly_income:,.2f}, "
            f"Percentage: {mean_percentage:.2%}, "
            f"Investment: ${investment:,.2f}, "
            f"Spending: ${spending:,.2f}, "
            f"Total Investment: ${total_investment:,.2f}"
        )

if __name__ == "__main__":
    args = parse_args()
    # Apply profile and/or overrides
    if args.profile:
        parameters.apply_profile(args.profile)
    if args.t is not None:
        parameters.HIST_T = args.t
    if args.hist_k is not None:
        parameters.HIST_K = args.hist_k
    if args.scale_k is not None:
        parameters.SCALE_K = args.scale_k
    run_simulation(args)
