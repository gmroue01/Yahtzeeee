import "./LiveGameFeed.css";

export default function LiveGameFeed({ entries }) {
  return (
    <div className="live-feed">
      <div className="live-feed__title">Journal en direct</div>
      <ul className="live-feed__list">
        {entries.length === 0 && <li className="live-feed__empty">En attente d'événements d'entraînement…</li>}
        {entries.map((entry) => (
          <li key={entry.id}>{entry.text}</li>
        ))}
      </ul>
    </div>
  );
}
