import "./ChartCard.css";

export default function ChartCard({ title, children }) {
  return (
    <div className="chart-card">
      <div className="chart-card__title">{title}</div>
      <div className="chart-card__body">{children}</div>
    </div>
  );
}
