"""
UI and layout constants for the Yahtzee game.

Values here are either fixed (chosen freely) or derived (calculated
from other constants, e.g. to center an element). Derived values are
commented as such.
"""

# --- Figure ---

FIGURES = ["aces", "twos", "threes", "fours", "fives", "sixes", "3 of a kind",
           "4 of a kind", "full house", "small straight", "large straight", "yathzee", "chance"]

FIGURES_SCORE = ["sum of the dice",
                 "sum ot the dice",
                 "sum ot the dice",
                 "sum ot the dice",
                 "sum ot the dice",
                 "sum ot the dice",
                 "sum ot the dice",
                 "sum ot the dice",
                 "25 points",
                 "30 points",
                 "40 points",
                 "50 points",
                 "sum ot the dice"
                 ]

NUM_FIGURES = len(FIGURES)
X_START_FIGURE = 1000
Y_START_FIGURE = 50
FIGURE_SIZE_WIDTH = 100
FIGURE_SIZE_HEIGHT = 80
FIGURE_SPACING = 50


FIGURE_COL_SPACING = 20
FIGURE_ROW_SPACING = 15

NUM_COLS = 2
NUM_ROW = 7

# --- Screen ---

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720


# --- Game ---

GAME_TITLE = "YAHTZEE (made by L1Sa)"


# --- Colors ---

COLOR_BACKGROUND = (135, 206, 235)  # sky blue


# --- Dice ---

NUM_DICE = 5
DICE_SIZE = 50
DICE_SPACING = 20

# Derived: total width of the 5-dice row, used to center it horizontally.
TOTAL_WIDTH_DICE = NUM_DICE * DICE_SIZE + (NUM_DICE - 1) * DICE_SPACING
X_START_DICE = (SCREEN_WIDTH - TOTAL_WIDTH_DICE) / 2
Y_START_DICE = 300


# --- Title ---

# TITLE_WIDTH is a rough estimate for layout purposes only — the real
# width depends on the rendered text and is recomputed at runtime.
TITLE_WIDTH = 100
X_TITLE = (SCREEN_WIDTH - TITLE_WIDTH) / 2
Y_TITLE = 5


# --- Remaining rolls ---
MAX_ROLLS = 3

X_ROLLS_LEFT = 600
Y_ROLLS_LEFT = 100


# --- Submit button ---
SUBMIT_FIGURE_HEIGHT = 80
SUBMIT_FIGURE_WIDTH = 100
X_SUBMIT_FIGURE = (SCREEN_WIDTH - SUBMIT_FIGURE_WIDTH)/2
Y_SUBMIT_FIGURE = 650

# --- Grid ---


Y_START_GRID = 50
X_START_GRID = 50
GRID_SPACING = 20
GRID_LINE_WIDTH = 100
GRID_LINE_HEIGHT = 50

# --- show grid btn ---

X_SHOW_GRID_BTN = 50
Y_SHOW_GRID_BTN = 500

SHOW_GRID_BTN_SIZE = 100
