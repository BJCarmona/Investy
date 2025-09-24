"""
Centralized parameters and optional presets for Investy.
Modify these defaults or apply a profile at runtime.
"""

# History (sigmoid) parameters
HIST_T = 120  # months
HIST_K = 0.01

# Scaling parameter s(level) = 1 + SCALE_K * level^2
SCALE_K = 0.02


def apply_profile(name: str):
    """
    Apply a preset profile by mutating module-level parameters.
    conservative: slower tapering, less scaling pressure
    moderate: default
    aggressive: faster tapering, higher scaling pressure
    """
    global HIST_T, HIST_K, SCALE_K
    preset = name.lower()
    if preset == "conservative":
        HIST_T = 180
        HIST_K = 0.008
        SCALE_K = 0.015
    elif preset == "moderate":
        HIST_T = 120
        HIST_K = 0.01
        SCALE_K = 0.02
    elif preset == "aggressive":
        HIST_T = 90
        HIST_K = 0.012
        SCALE_K = 0.03
    else:
        raise ValueError(f"Unknown profile: {name}")
