"""Shared figure style for all Group 13 notebooks (same look and colours on every slide)."""
import logging
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# no warning spam if a font is missing on a teammate's machine (it falls back to DejaVu Sans)
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

FIG_DIR = Path(__file__).resolve().parent / "figures"

# colours: blue / orange = the two main series, LIGHT = "not applicable" / background
BLUE, ORANGE, LIGHT = "#2a78d6", "#eb6834", "#d9d8d3"
INK, INK_2, INK_3, GRID = "#1f1f1d", "#52514e", "#8a8984", "#e9e8e4"
SOURCE = "Source: Yelp Open Dataset, Philadelphia (instructor full tier)  ·  DDAM 2026/27  ·  Group 13"

mpl.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"],
    "font.size": 10.5,
    "figure.dpi": 110, "savefig.dpi": 220,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.edgecolor": INK_3, "axes.linewidth": 0.8,
    "axes.labelcolor": INK_2, "axes.labelsize": 10,
    "xtick.color": INK_2, "ytick.color": INK_2,
    "xtick.major.size": 0, "ytick.major.size": 0,      # labels only, no tick marks
    "xtick.major.pad": 7, "ytick.major.pad": 6,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True,
    "legend.frameon": False, "legend.fontsize": 9.5,
})


def thousands(ax):
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1000:.0f}k" if v >= 1000 else f"{v:.0f}"))


def frame(fig, title, subtitle, top=0.75):
    # title block on the figure (not the axes) + source line at the bottom
    fig.subplots_adjust(top=top, bottom=0.14, left=0.07, right=0.97)
    fig.text(0.02, 0.965, title, fontsize=15, fontweight="semibold", color=INK, va="top")
    fig.text(0.02, 0.885, subtitle, fontsize=10.5, color=INK_2, va="top")
    fig.text(0.02, 0.015, SOURCE, fontsize=8, color=INK_3, va="bottom")


def save(fig, name):
    FIG_DIR.mkdir(exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.png", bbox_inches="tight", pad_inches=0.15)
