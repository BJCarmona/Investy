# Investy

A tiny, illustrative Python project that replaces the flat “invest 10% of income” rule with adaptive, history-aware investment curves across log-scaled income levels. It’s a demo-quality project meant to showcase thinking, not a production app.

## Why
- The flat 10% is inefficient: early dollars are most valuable; later, portfolio growth dominates.
- Income realities differ: 10% can be too hard for low incomes and too low for high incomes.
- Curves per level: start high, taper over time as history accumulates and scaling increases.

## How It Works
- Levels: Income is segmented into log2 levels of size `[32 * 2^(L-1), 32 * 2^L)`.
- History: Each level tracks how many months it’s been reached. More history → lower new contributions.
- Percentage: `P = (sigmoid(history) / s(level)) + (s(level) - 1)/s(level)`, where `s(level) = 1 + k*level^2`.
- Weighted mean: For a given income, per-level percentages are weighted by the amount in each level’s band.

## Repo Layout
- `main.py`: CLI to enter user + monthly income, prints weighted mean percentage.
- `simulation.py`: 24-month simulation; fixed income, portfolio compounds monthly.
- `formulas/`: `investment_percentage.py`, `history.py`, `scaling.py`.
- `utils/`: `level_calculator.py`, `data_manager.py` (auto-creates user JSON).
- `users/`: JSON state per user (history and last percentage).

## Quick Start
Requires Python 3.10+.
Optional: `pip install -r requirements.txt` to enable PNG plots.

1) Create or use a user (auto-created on first run):
```
python main.py
# Enter username: dummy_user
# Enter the total money earned this month: 14000
```

2) Run the simulation (prints month-by-month stats):
```
python simulation.py
```

## CLI Usage

Main calculator:
```
python main.py --user dummy_user --income 14000 --breakdown \
  --profile moderate  # or: conservative / aggressive

# Overrides (optional)
python main.py -u dummy_user -i 14000 --preview --t 120 --hist-k 0.01 --scale-k 0.02
```

Simulation:
```
python simulation.py --user simulation_user --income 14000 --years 2 --rate 0.02 \
  --profile moderate
```

Visualization (optional; writes PNGs if matplotlib is installed, else prints tables):
```
python visualization.py --level 5 --months 240 --max-level 12 --profile moderate
```

More end-to-end examples with commands and outputs live in `EXAMPLES.md`.

## Examples

- Main (preview, with breakdown): see `examples/sample_output_main.txt` for a full sample.
  - Command: `python main.py --user dummy_user --income 14000 --breakdown --preview --profile moderate`
  - Output shows a weighted mean percentage and per-level percentages from L1 to L9 for $14k.

- Simulation (2 years at 2% monthly growth): see `examples/sample_output_simulation.txt` for the first 6 months.
  - Command: `python simulation.py --user simulation_user --income 14000 --years 2 --rate 0.02 --profile moderate`
  - Output logs month-by-month income, percentage, investment, spending, and total investment.

Note: Example outputs are illustrative; actual values can vary with parameters and history.

## Notes & Assumptions
- Levels now align with bounds via floor+offset: level 1 covers `[32, 64)`. Amounts `< 32` → level `0`.
- `data_manager.load_user_data` auto-creates a minimal user file if missing.
- The simulation keeps monthly income fixed and compounds returns inside the portfolio to avoid double counting.
- The history-based sigmoid starts aggressively and tapers with time; tune `t` and `k` in `percentage_level` and `scaling.s` to adjust.

## Example JSON
`users/dummy_user.json` (auto-created):
```
{
  "levels": {}
}
```
As you run `main.py` or the simulation, levels will accumulate `history` and `last_percentage` values.

## Roadmap / Improvements (if you want to extend)
- Small tests for level boundaries and JSON persistence.
- CSV export for simulation and breakdowns.
- Optional caps (e.g., max early percentage) for conservative profiles.

---
This is intentionally lightweight and demo-focused. Enjoy showing it off!
