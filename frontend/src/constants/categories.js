// Keys must exactly match the backend's canonical CHOICES list
// (backend/app/rules/figures.py) — this is the contract both sides share.
export const CATEGORIES = [
  { key: "aces", label: "As", hint: "1 pt / dé", section: "upper" },
  { key: "twos", label: "Deux", hint: "2 pts / dé", section: "upper" },
  { key: "threes", label: "Trois", hint: "3 pts / dé", section: "upper" },
  { key: "fours", label: "Quatre", hint: "4 pts / dé", section: "upper" },
  { key: "fives", label: "Cinq", hint: "5 pts / dé", section: "upper" },
  { key: "sixes", label: "Six", hint: "6 pts / dé", section: "upper" },
  { key: "3 of a kind", label: "Brelan", hint: "Somme des dés", section: "lower" },
  { key: "4 of a kind", label: "Carré", hint: "Somme des dés", section: "lower" },
  { key: "full house", label: "Full", hint: "25 pts", section: "lower" },
  { key: "small straight", label: "Petite suite", hint: "30 pts", section: "lower" },
  { key: "large straight", label: "Grande suite", hint: "40 pts", section: "lower" },
  { key: "yahtzee", label: "Yahtzee", hint: "50 pts", section: "lower" },
  { key: "chance", label: "Chance", hint: "Somme des dés", section: "lower" },
];

export const UPPER_BONUS_THRESHOLD = 63;
export const UPPER_BONUS_POINTS = 35;
export const MAX_ROLLS = 3;
export const NUM_DICE = 5;
