import { useEffect } from "react";
import "./Toast.css";

export default function Toast({ message, onDismiss, tone = "error" }) {
  useEffect(() => {
    if (!message) return;
    const id = setTimeout(onDismiss, 4000);
    return () => clearTimeout(id);
  }, [message, onDismiss]);

  if (!message) return null;

  return (
    <div className={`toast toast--${tone}`} role="alert">
      <span>{message}</span>
      <button type="button" className="toast__close" onClick={onDismiss} aria-label="Fermer">
        ×
      </button>
    </div>
  );
}
