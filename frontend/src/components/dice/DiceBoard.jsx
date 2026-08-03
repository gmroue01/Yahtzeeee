import Die from "./Die";
import "./DiceBoard.css";

export default function DiceBoard({ dice, kept, rolling, onToggleKeep, disabled }) {
  return (
    <div className="dice-board">
      {dice.map((value, i) => (
        <Die
          key={i}
          value={value}
          kept={kept[i]}
          rolling={rolling}
          disabled={disabled || value === 0}
          onClick={() => onToggleKeep(i)}
        />
      ))}
    </div>
  );
}
