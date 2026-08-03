import { CATEGORIES, UPPER_BONUS_POINTS, UPPER_BONUS_THRESHOLD } from "../constants/categories";

const UPPER_KEYS = CATEGORIES.filter((c) => c.section === "upper").map((c) => c.key);
const LOWER_KEYS = CATEGORIES.filter((c) => c.section === "lower").map((c) => c.key);

// Derives the upper/lower/bonus display breakdown from a grid of already-scored
// points. This does not re-implement any Yahtzee scoring rule — it only sums
// numbers the backend already computed, purely for the read-only "Modèle" view
// where events don't carry the subtotal breakdown, only the combined total.
export function computeSectionTotals(grid) {
  const sum = (keys) => keys.reduce((total, key) => total + (grid?.[key] ?? 0), 0);
  const upperTotal = sum(UPPER_KEYS);
  const upperBonus = upperTotal >= UPPER_BONUS_THRESHOLD ? UPPER_BONUS_POINTS : 0;
  const lowerTotal = sum(LOWER_KEYS);
  return { upperTotal, upperBonus, lowerTotal };
}
