# Investy Examples

This document provides example runs and outputs you can show in a demo. Outputs are illustrative; your numbers may vary with parameters and user history.

## 1) Single-Run Breakdown (Preview)

Command:
```
python main.py --user dummy_user --income 14000 --breakdown --preview --profile moderate
```

Output (excerpt):
```
Mean Investment Percentage: 88.40%
Per-level breakdown:
  Level  1 | Range $32.00 | P=77.26%
  Level  2 | Range $64.00 | P=78.65%
  Level  3 | Range $128.00 | P=80.75%
  Level  4 | Range $256.00 | P=83.73%
  Level  5 | Range $512.00 | P=87.68%
  Level  6 | Range $1,024.00 | P=92.45%
  Level  7 | Range $2,048.00 | P=97.30%
  Level  8 | Range $4,096.00 | P=99.38%
  Level  9 | Range $6,840.00 | P=91.10%
```

Interpretation:
- Higher levels start with high contributions that taper with history.
- Weighted mean reflects each level’s share of the total income range.
- `--preview` avoids mutating user history (safe for demos).

## 2) 24-Month Simulation

Command:
```
python simulation.py --user simulation_user --income 14000 --years 2 --rate 0.02 --profile moderate
```

Output (first 6 months):
```
Month    1: Income: $14,000.00, Percentage: 88.40%, Investment: $12,376.00, Spending: $1,624.00, Total Investment: $12,623.52
Month    2: Income: $14,000.00, Percentage: 88.15%, Investment: $12,341.00, Spending: $1,659.00, Total Investment: $25,247.64
Month    3: Income: $14,000.00, Percentage: 87.92%, Investment: $12,309.08, Spending: $1,690.92, Total Investment: $38,004.02
Month    4: Income: $14,000.00, Percentage: 87.69%, Investment: $12,276.42, Spending: $1,723.58, Total Investment: $50,992.10
Month    5: Income: $14,000.00, Percentage: 87.47%, Investment: $12,246.16, Spending: $1,753.84, Total Investment: $64,213.06
Month    6: Income: $14,000.00, Percentage: 87.26%, Investment: $12,216.40, Spending: $1,783.60, Total Investment: $77,666.38
```

Interpretation:
- Mean percentage gradually tapers as level history accumulates.
- Income remains fixed; returns compound inside the portfolio (no double counting).
- Good to show compounding effect and adaptive tapering.

## Reproduce / Customize
- Profiles: `--profile conservative | moderate | aggressive`
- Overrides: `--t`, `--hist-k`, `--scale-k`
- Non-mutating preview: add `--preview` to `main.py` runs
- Visualization: `python visualization.py --level 5 --months 240 --max-level 12`

For full sample outputs, see the files in `examples/`.
