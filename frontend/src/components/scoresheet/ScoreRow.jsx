export default function ScoreRow({
  category,
  score,
  isValid,
  hasRolled,
  isSelected,
  interactive,
  potentialScore,
  onSelect,
}) {
  const used = score != null;

  const classes = [
    "score-row",
    used ? "score-row--used" : "",
    isSelected ? "score-row--selected" : "",
    !used && hasRolled && isValid ? "score-row--valid" : "",
    interactive && !used ? "score-row--clickable" : "",
  ]
    .filter(Boolean)
    .join(" ");

  return (
    <li
      className={classes}
      onClick={interactive && !used ? () => onSelect(category.key) : undefined}
      role={interactive && !used ? "button" : undefined}
      tabIndex={interactive && !used ? 0 : undefined}
    >
      <span className="score-row__label">{category.label}</span>
      <span className="score-row__hint">{category.hint}</span>
      <span className="score-row__score">
        {used ? score : hasRolled && isValid && potentialScore != null ? potentialScore : "—"}
      </span>
    </li>
  );
}
