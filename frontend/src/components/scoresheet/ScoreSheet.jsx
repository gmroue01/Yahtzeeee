import { CATEGORIES, UPPER_BONUS_POINTS, UPPER_BONUS_THRESHOLD } from "../../constants/categories";
import ScoreRow from "./ScoreRow";
import "./ScoreSheet.css";

export default function ScoreSheet({
  grid,
  validFigures = {},
  potentialScores = {},
  hasRolled,
  selectedFigure,
  onSelect,
  interactive = true,
  upperTotal,
  upperBonus,
  lowerTotal,
  totalScore,
}) {
  const upper = CATEGORIES.filter((c) => c.section === "upper");
  const lower = CATEGORIES.filter((c) => c.section === "lower");

  return (
    <div className="score-sheet">
      <div className="score-sheet__header">Feuille de score</div>

      <ul className="score-sheet__list">
        {upper.map((category) => (
          <ScoreRow
            key={category.key}
            category={category}
            score={grid?.[category.key]}
            isValid={validFigures[category.key]}
            potentialScore={potentialScores[category.key]}
            hasRolled={hasRolled}
            isSelected={selectedFigure === category.key}
            interactive={interactive}
            onSelect={onSelect}
          />
        ))}
      </ul>

      <div className="score-sheet__subtotal">
        <span>Total supérieur</span>
        <span>{upperTotal ?? 0}</span>
      </div>
      <div className="score-sheet__subtotal score-sheet__subtotal--bonus">
        <span>Bonus (≥ {UPPER_BONUS_THRESHOLD} pts → +{UPPER_BONUS_POINTS})</span>
        <span>{upperBonus ?? 0}</span>
      </div>

      <ul className="score-sheet__list">
        {lower.map((category) => (
          <ScoreRow
            key={category.key}
            category={category}
            score={grid?.[category.key]}
            isValid={validFigures[category.key]}
            potentialScore={potentialScores[category.key]}
            hasRolled={hasRolled}
            isSelected={selectedFigure === category.key}
            interactive={interactive}
            onSelect={onSelect}
          />
        ))}
      </ul>

      <div className="score-sheet__subtotal">
        <span>Total inférieur</span>
        <span>{lowerTotal ?? 0}</span>
      </div>

      <div className="score-sheet__total">
        <span>Score total</span>
        <span>{totalScore ?? 0}</span>
      </div>
    </div>
  );
}
