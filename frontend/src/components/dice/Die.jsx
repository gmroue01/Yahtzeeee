import { useEffect, useRef, useState } from "react";
import "./Die.css";

const PIP_LAYOUTS = {
  1: ["b2"],
  2: ["a3", "c1"],
  3: ["a3", "b2", "c1"],
  4: ["a1", "a3", "c1", "c3"],
  5: ["a1", "a3", "b2", "c1", "c3"],
  6: ["a1", "a3", "b1", "b3", "c1", "c3"],
};

export default function Die({ value, kept, rolling, onClick, disabled }) {
  const [displayValue, setDisplayValue] = useState(value || 1);
  const wasRolling = useRef(false);

  useEffect(() => {
    if (rolling && !kept) {
      const id = setInterval(() => {
        setDisplayValue(1 + Math.floor(Math.random() * 6));
      }, 70);
      wasRolling.current = true;
      return () => clearInterval(id);
    }
    if (value) setDisplayValue(value);
  }, [rolling, kept, value]);

  const justSettled = wasRolling.current && !rolling;
  if (!rolling) wasRolling.current = false;

  const pips = PIP_LAYOUTS[displayValue] || [];

  return (
    <button
      type="button"
      className={[
        "die",
        kept ? "die--kept" : "",
        rolling && !kept ? "die--rolling" : "",
        justSettled ? "die--settle" : "",
      ]
        .filter(Boolean)
        .join(" ")}
      onClick={onClick}
      disabled={disabled}
      aria-pressed={kept}
      aria-label={`Dé : ${displayValue}${kept ? ", gardé" : ""}`}
    >
      <span className="die__face">
        {pips.map((area) => (
          <span key={area} className="die__pip" style={{ gridArea: area }} />
        ))}
      </span>
    </button>
  );
}
