"""Shared plotting style for the figures/ suite.

Light-mode palette (dataviz reference palette): surface #fcfcfb, ink
#0b0b0b, categorical slots blue/orange/aqua/yellow/magenta, status
good/warning/critical reserved for the invariance grid.  All figures are
deterministic and headless (Agg).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# surfaces / ink
SURFACE = "#fcfcfb"
PAGE = "#f9f9f7"
INK = "#0b0b0b"
INK2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
BASELINE = "#c3c2b7"

# categorical slots (fixed order, never cycled)
BLUE = "#2a78d6"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
YELLOW = "#eda100"
MAGENTA = "#e87ba4"
SERIES = [BLUE, ORANGE, AQUA, YELLOW, MAGENTA]

# sequential blue ramp (light steps for area fills)
SEQ_100 = "#cde2fb"
SEQ_250 = "#86b6ef"
SEQ_400 = "#3987e5"
SEQ_550 = "#1c5cab"

# status palette (reserved: invariance grades only)
GOOD = "#0ca30c"
WARNING = "#fab219"
CRITICAL = "#d03b3b"


def apply():
    plt.rcParams.update({
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "text.color": INK,
        "axes.edgecolor": BASELINE,
        "axes.labelcolor": INK2,
        "axes.titlecolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelcolor": INK2,
        "ytick.labelcolor": INK2,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans"],
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "legend.frameon": False,
        "savefig.dpi": 160,
    })
