import ChartCard from "./ChartCard";
import MetricLineChart from "./MetricLineChart";

export default function WinrateChart({ data }) {
  return (
    <ChartCard title="Taux de victoire">
      <MetricLineChart data={data} dataKey="winrate" color="#c98f12" unit="%" />
    </ChartCard>
  );
}
