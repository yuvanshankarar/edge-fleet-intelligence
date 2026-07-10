import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid
} from "recharts";

function VehicleTrendChart({ data = [] }) {

  return (
    <div
      style={{
        background:
          "linear-gradient(145deg,#111827,#0f172a)",
        border:
          "1px solid rgba(255,255,255,0.08)",
        borderRadius: "20px",
        padding: "20px",
        minHeight: "420px",
        width: "100%"
      }}
    >
      <h2
        style={{
          marginBottom: "20px"
        }}
      >
        Vehicle Activity Trend
      </h2>

      <div
        style={{
          width: "100%",
          height: "320px"
        }}
      >
       <ResponsiveContainer
  width="100%"
  height={300}
>
          <LineChart
            data={data}
            margin={{
              top: 10,
              right: 30,
              left: 10,
              bottom: 10
            }}
          >
            <CartesianGrid
              stroke="#334155"
            />

            <XAxis
              dataKey="time"
              stroke="#94a3b8"
            />

            <YAxis
              stroke="#94a3b8"
            />

            <Tooltip />

            <Line
              type="monotone"
              dataKey="vehicles"
              stroke="#22d3ee"
              strokeWidth={3}
              dot={{
                r: 4
              }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default VehicleTrendChart;