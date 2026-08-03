import { MAX_ROLLS } from "../../constants/categories";
import "./RollsLeftIndicator.css";

export default function RollsLeftIndicator({ rollsLeft }) {
  return (
    <div className="rolls-left" role="status" aria-label={`${rollsLeft} lancers restants`}>
      {Array.from({ length: MAX_ROLLS }).map((_, i) => (
        <span key={i} className={`rolls-left__pip ${i < rollsLeft ? "is-filled" : ""}`} />
      ))}
      <span className="rolls-left__label">
        {rollsLeft} lancer{rollsLeft > 1 ? "s" : ""} restant{rollsLeft > 1 ? "s" : ""}
      </span>
    </div>
  );
}
