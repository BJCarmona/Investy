"""
Lightweight visualization utilities for Investy.
If matplotlib is installed, generates simple PNG plots; otherwise prints tables.
"""

import os
import argparse
from formulas.investment_percentage import percentage_level_preview
from utils.level_calculator import calculate_level
import parameters


def try_matplotlib():
    try:
        import matplotlib.pyplot as plt  # type: ignore
        return plt
    except Exception:
        return None


def percentage_by_history(user: str, level: int, max_months: int):
    xs = list(range(0, max_months + 1))
    ys = [percentage_level_preview(user, level, t=parameters.HIST_T, k=parameters.HIST_K) for _ in xs]
    # Note: preview uses current history in JSON; for pure synthetic view treat history as x.
    # We'll compute a synthetic curve instead:
    from formulas.investment_percentage import _compute_percentage  # type: ignore
    ys = [_compute_percentage(level, h, parameters.HIST_T, parameters.HIST_K) for h in xs]
    return xs, ys


def baseline_by_level(user: str, max_level: int):
    levels = list(range(1, max_level + 1))
    from formulas.investment_percentage import _compute_percentage  # type: ignore
    ys = [_compute_percentage(L, 0, parameters.HIST_T, parameters.HIST_K) for L in levels]
    return levels, ys


def main():
    parser = argparse.ArgumentParser(description="Visualize Investy percentages")
    parser.add_argument("--user", "-u", type=str, default="dummy_user", help="User (used only to access parameters; preview is synthetic)")
    parser.add_argument("--level", "-l", type=int, default=5, help="Level to visualize over history")
    parser.add_argument("--months", "-m", type=int, default=240, help="Max months for history curve")
    parser.add_argument("--max-level", type=int, default=12, help="Max level for baseline chart")
    parser.add_argument("--profile", choices=["conservative", "moderate", "aggressive"], help="Parameter preset")
    parser.add_argument("--t", type=int, help="History threshold override")
    parser.add_argument("--hist-k", type=float, help="History sigmoid steepness override")
    parser.add_argument("--scale-k", type=float, help="Scaling factor override for s(level)")
    parser.add_argument("--outdir", type=str, default="plots", help="Output directory for PNGs")
    return_args = parser.parse_args()

    # Apply profile and/or overrides
    if return_args.profile:
        parameters.apply_profile(return_args.profile)
    if return_args.t is not None:
        parameters.HIST_T = return_args.t
    if return_args.hist_k is not None:
        parameters.HIST_K = return_args.hist_k
    if return_args.scale_k is not None:
        parameters.SCALE_K = return_args.scale_k

    plt = try_matplotlib()
    xs, ys = percentage_by_history(return_args.user, return_args.level, return_args.months)
    Lvls, base = baseline_by_level(return_args.user, return_args.max_level)

    if plt is None:
        print("matplotlib not available; printing simple tables.")
        print("\nPercentage vs History (synthetic):")
        for x in range(0, min(25, len(xs)), 3):
            print(f"  month={xs[x]:>3} -> P={ys[x]:.2%}")
        print("\nBaseline P at history=0 by level:")
        for L, b in zip(Lvls, base):
            print(f"  level={L:>2} -> P={b:.2%}")
        return

    os.makedirs(return_args.outdir, exist_ok=True)

    # Plot percentage vs history
    fig1 = plt.figure()
    plt.plot(xs, [p * 100 for p in ys])
    plt.xlabel("History (months)")
    plt.ylabel("Percentage (%)")
    plt.title(f"Investy: P vs History @ level {return_args.level}")
    p1 = os.path.join(return_args.outdir, f"p_vs_history_level{return_args.level}.png")
    plt.grid(True, alpha=0.3)
    fig1.savefig(p1, dpi=160, bbox_inches="tight")
    plt.close(fig1)

    # Plot baseline by level
    fig2 = plt.figure()
    plt.plot(Lvls, [p * 100 for p in base], marker="o")
    plt.xlabel("Level")
    plt.ylabel("Baseline P at history=0 (%)")
    plt.title("Investy: Baseline P by Level")
    p2 = os.path.join(return_args.outdir, f"baseline_by_level.png")
    plt.grid(True, alpha=0.3)
    fig2.savefig(p2, dpi=160, bbox_inches="tight")
    plt.close(fig2)

    print("Saved:")
    print(f"  {p1}")
    print(f"  {p2}")


if __name__ == "__main__":
    main()

