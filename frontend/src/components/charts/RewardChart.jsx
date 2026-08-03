import ChartCard from "./ChartCard";
import MetricLineChart from "./MetricLineChart";

export default function RewardChart({ data }) {
  return (
    <ChartCard title="Récompense">
      <MetricLineChart data={data} dataKey="reward" color="#2e9e6b" />
    </ChartCard>
  );
}
