# main.py
"""
Main script to run the program, calculate the mean investment percentage dynamically,
and display the result.
"""

import argparse
from formulas.investment_percentage import percentage_level, percentage_level_preview
from utils.level_calculator import calculate_level
import parameters

def parse_args():
    parser = argparse.ArgumentParser(description="Investy: dynamic investing percentage calculator")
    parser.add_argument("--user", "-u", type=str, help="Username (JSON state auto-created if missing)")
    parser.add_argument("--income", "-i", type=float, help="Total income for the month")
    parser.add_argument("--preview", action="store_true", help="Do not mutate history / non-persistent preview")
    parser.add_argument("--profile", choices=["conservative", "moderate", "aggressive"], help="Parameter preset")
    parser.add_argument("--t", type=int, help="History threshold (overrides profile)")
    parser.add_argument("--hist-k", type=float, help="History sigmoid steepness (overrides profile)")
    parser.add_argument("--scale-k", type=float, help="Scaling factor k for s(level) (overrides profile)")
    parser.add_argument("--breakdown", action="store_true", help="Print per-level percentage breakdown")
    return parser.parse_args()


def main():
    """
    Main function to calculate and display the mean investment percentage.
    """
    args = parse_args()

    # Interactive fallback if args not provided
    user = args.user or input("Enter your username: ").strip()
    income_str = args.income if args.income is not None else input("Enter the total money earned this month: ")
    total_money = float(income_str)

    # Apply profile and/or overrides
    if args.profile:
        parameters.apply_profile(args.profile)
    if args.t is not None:
        parameters.HIST_T = args.t
    if args.hist_k is not None:
        parameters.HIST_K = args.hist_k
    if args.scale_k is not None:
        parameters.SCALE_K = args.scale_k

    # Calculate the highest level reached this month
    current_level = calculate_level(total_money)

    if current_level == 0:
        print("No income this month. No calculations needed.")
        return

    # Dynamically calculate weighted percentages and update JSON data
    total_range = 0
    weighted_sum = 0
    per_level = []
    for level in range(1, current_level + 1):
        if args.preview:
            percentage = percentage_level_preview(user, level)
        else:
            percentage = percentage_level(user, level)
        lower_bound = 32 * (2 ** (level - 1))  # Lower bound of the level
        upper_bound = 32 * (2 ** level)  # Upper bound of the level
        level_range = min(total_money, upper_bound) - lower_bound
        if level_range > 0:
            total_range += level_range
            weighted_sum += percentage * level_range
            per_level.append((level, percentage, level_range))

    # Calculate the mean investment percentage
    mean_percentage = weighted_sum / total_range if total_range > 0 else 0

    # Display the mean investment percentage
    print(f"\nMean Investment Percentage: {mean_percentage:.2%}")
    if args.breakdown:
        print("Per-level breakdown:")
        for level, p, rng in per_level:
            print(f"  Level {level:>2} | Range ${rng:,.2f} | P={p:.2%}")

if __name__ == "__main__":
    main()
