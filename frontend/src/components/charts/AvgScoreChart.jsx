import ChartCard from "./ChartCard";
import MetricLineChart from "./MetricLineChart";

export default function AvgScoreChart({ data }) {
  return (
    <ChartCard title="Score moyen">
      <MetricLineChart data={data} dataKey="avg_score" color="#6b4226" />
    </ChartCard>
  );
}
