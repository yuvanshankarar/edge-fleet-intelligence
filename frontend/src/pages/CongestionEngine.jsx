import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";
import VehicleTrendChart from "../components/VehicleTrendChart";

function CongestionEngine() {

  const [dashboard, setDashboard] =
    useState(null);

  const [insights, setInsights] =
    useState(null);

  const [trendData, setTrendData] =
    useState([]);

  useEffect(() => {

   const fetchData = async () => {
  try {

    const simulationRes =
      await api.get("/simulation");

    setDashboard(
      simulationRes.data
    );

    const insightsRes =
      await api.get("/fleet-insights");

    setInsights(
      insightsRes.data
    );

    const trendRes =
      await api.get("/vehicle-trend");

    setTrendData(
      trendRes.data || []
    );

  } catch (err) {

    console.error(
      "Congestion Engine Error:",
      err
    );

  }
};

    fetchData();

    const interval =
      setInterval(
        fetchData,
        5000
      );

    return () =>
      clearInterval(
        interval
      );

  }, []);

  if (!dashboard) {

    return (
      <>
        <Header />
        <h2>
          Loading...
        </h2>
      </>
    );

  }

  return (
  <>
    <Header />

    <h1
      style={{
        marginBottom: "20px"
      }}
    >
      🚦 Congestion Engine
    </h1>

    {/* SCENARIO CARDS */}

   <div
  style={{
    display: "grid",
    gridTemplateColumns:
      "repeat(4,1fr)",
    gap: "20px"
  }}
>

  <Card
    title="WAIT REDUCTION"
    value={`${dashboard?.scenario_a?.waiting_reduction ?? 0}%`}
    color="#22d3ee"
  />

  <Card
    title="FUEL SAVING"
    value={`${dashboard?.scenario_a?.fuel_reduction ?? 0}%`}
    color="#4ade80"
  />

  <Card
    title="ESTIMATED SAVING"
    value={`₹${dashboard?.scenario_a?.saving ?? 0}`}
    color="#f59e0b"
  />

  <Card
    title="RISK LEVEL"
    value={
      dashboard?.scenario_b?.risk ?? "LOW"
    }
    color={
      dashboard?.scenario_b?.risk === "HIGH"
        ? "#ef4444"
        : dashboard?.scenario_b?.risk === "MEDIUM"
        ? "#f59e0b"
        : "#22c55e"
    }
  />

</div>

    {/* AI SIMULATION */}

   <p
  style={{
    color: "#cbd5e1",
    lineHeight: "1.8"
  }}
>
  Opening an additional yard bay could
  reduce waiting time by

  <strong>
    {" "}
    {dashboard?.scenario_a?.waiting_reduction ?? 0}%
  </strong>

  , reduce fuel consumption by

  <strong>
    {" "}
    {dashboard?.scenario_a?.fuel_reduction ?? 0}%
  </strong>

  and generate operational savings of

  <strong>
    {" "}
    ₹{dashboard?.scenario_a?.saving ?? 0}
  </strong>

  .
</p>

<p
  style={{
    color: "#cbd5e1"
  }}
>
  Current risk level is

  <strong>
    {" "}
    {dashboard?.scenario_b?.risk ?? "LOW"}
  </strong>

  .

  Expected congestion buildup in

  <strong>
    {" "}
    {dashboard?.scenario_b?.congestion_in ?? 0}
    {" "}
    minutes
  </strong>

  .
</p>

    {/* TREND CHART */}

   <div
  style={{
    marginTop: "25px",
    width: "100%",
    minHeight: "420px"
  }}
>
  <VehicleTrendChart
    data={trendData}
  />
</div>

    {/* AI FORECAST */}

    <div
      style={{
        marginTop: "25px",
        background:
          "linear-gradient(145deg,#111827,#0f172a)",
        border:
          "1px solid rgba(255,255,255,0.08)",
        borderRadius: "20px",
        padding: "25px"
      }}
    >
      <h2>
        🧠 AI Congestion Advisor
      </h2>

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(2,1fr)",
          gap: "20px",
          marginTop: "20px"
        }}
      >
        <div>
          <p style={{ color: "#94a3b8" }}>
            Forecast Vehicles
          </p>

          <h2 style={{ color: "#22d3ee" }}>
            {insights?.forecast}
          </h2>
        </div>

        <div>
          <p style={{ color: "#94a3b8" }}>
            Confidence
          </p>

          <h2 style={{ color: "#4ade80" }}>
            {insights?.confidence}%
          </h2>
        </div>

        <div>
          <p style={{ color: "#94a3b8" }}>
            Risk Level
          </p>

          <h2
            style={{
              color:
                insights?.risk === "HIGH"
                  ? "#ef4444"
                  : insights?.risk === "MEDIUM"
                  ? "#f59e0b"
                  : "#22c55e"
            }}
          >
            {insights?.risk}
          </h2>
        </div>

        <div>
          <p style={{ color: "#94a3b8" }}>
            Recommendation
          </p>

          <h3
            style={{
              color: "#cbd5e1"
            }}
          >
            {insights?.recommendation}
          </h3>
        </div>
      </div>
    </div>

  </>
);
}

function Card({
  title,
  value,
  color
}) {

  return (
    <div
      style={{
        background:
          "linear-gradient(145deg,#111827,#0f172a)",
        border:
          "1px solid rgba(255,255,255,0.08)",
        borderRadius: "20px",
        padding: "20px"
      }}
    >
      <p
        style={{
          color: "#94a3b8"
        }}
      >
        {title}
      </p>

      <h1
        style={{
          color,
          margin: 0
        }}
      >
        {value}
      </h1>
    </div>
  );
}

export default CongestionEngine;