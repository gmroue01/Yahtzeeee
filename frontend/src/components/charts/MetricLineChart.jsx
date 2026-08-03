import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function MetricLineChart({ data, dataKey, color, unit = "" }) {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <LineChart data={data} margin={{ top: 4, right: 8, bottom: 0, left: -20 }}>
        <CartesianGrid stroke="var(--cream-dark)" strokeDasharray="3 3" />
        <XAxis dataKey="episode" tick={{ fontSize: 11, fill: "var(--ink-soft)" }} />
        <YAxis tick={{ fontSize: 11, fill: "var(--ink-soft)" }} />
        <Tooltip
          formatter={(value) => [`${value}${unit}`, undefined]}
          labelFormatter={(episode) => `Épisode ${episode}`}
          contentStyle={{ fontFamily: "var(--font-body)", fontSize: "0.85rem" }}
        />
        <Line type="monotone" dataKey={dataKey} stroke={color} strokeWidth={2} dot={false} isAnimationActive={false} />
      </LineChart>
    </ResponsiveContainer>
  );
}
