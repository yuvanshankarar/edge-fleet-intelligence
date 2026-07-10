import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";
import VehicleTrendChart from "../components/VehicleTrendChart";


function FleetOpsSummary() {

  const [summary, setSummary] = useState(null);
  const [insights, setInsights] =
  useState(null);

  const [analytics, setAnalytics] =
  useState(null);

  const [trendData, setTrendData] =
    useState([]);
    const [metrics, setMetrics] =
  useState(null);

 useEffect(() => {

 const fetchDashboard = async () => {

  try {

    const dashboardRes =
      await api.get("/fleet-summary");

    setSummary({
      activeVehicles:
        dashboardRes.data.active_vehicles,
      utilization:
        dashboardRes.data.utilization,
      congestion:
        dashboardRes.data.congestion,
      freeSlots:
        dashboardRes.data.free_slots,
    });

    const insightRes =
      await api.get("/fleet-insights");

    setInsights(
      insightRes.data
    );

    const analyticsRes =
      await api.get(
        "/fleet-analytics"
      );

    setAnalytics(
      analyticsRes.data
    );
    const metricsRes =
  await api.get(
    "/executive-metrics"
  );

setMetrics(
  metricsRes.data
);

    const trendRes =
      await api.get(
        "/vehicle-trend"
      );

    setTrendData(
      trendRes.data
    );

  } catch (err) {

    console.error(
      "Dashboard Error:",
      err
    );

  }

};

  fetchDashboard();

  const interval =
    setInterval(
      fetchDashboard,
      5000
    );

  return () => {

    clearInterval(
      interval
    );

  };

}, []);

  if (!summary) {

    return (
      <>
        <Header />

        <h2>
          Loading dashboard...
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
      Fleet Operations Summary
    </h1>

    {/* KPI CARDS */}

    <div
      style={{
        display: "grid",
        gridTemplateColumns: "repeat(4,1fr)",
        gap: "20px"
      }}
    >
      <Card
        title="ACTIVE VEHICLES"
        value={summary.activeVehicles}
        color="#22d3ee"
      />

      <Card
        title="YARD UTILIZATION"
        value={`${summary.utilization}%`}
        color="#4ade80"
      />

      <Card
        title="FREE SLOTS"
        value={summary.freeSlots}
        color="#f59e0b"
      />

      <Card
        title="CONGESTION"
        value={summary.congestion}
        color="#ef4444"
      />
    </div>
    <div
  style={{
    display: "grid",
    gridTemplateColumns:
      "repeat(3,1fr)",
    gap: "20px",
    marginTop: "25px"
  }}
>
 <Card
  title="REVENUE IMPACT"
  value={`₹${metrics?.revenue_impact ?? 0}`}
  color="#22c55e"
/>

  <Card
  title="AVG WAITING"
  value={`${metrics?.avg_waiting ?? 0} min`}
  color="#f59e0b"
/>

  <Card
  title="CO₂ EMISSIONS"
  value={`${metrics?.co2 ?? 0} kg`}
  color="#22d3ee"
/>
</div>

    {/* TREND ANALYTICS */}

   <div
  style={{
    display: "grid",
    gridTemplateColumns:
      "repeat(3,1fr)",
    gap: "20px",
    marginBottom: "25px"
  }}
>
  <div>
    <p style={{ color: "#94a3b8" }}>
      Peak Traffic
    </p>

    <h2 style={{ color: "#22d3ee" }}>
      {analytics?.peak ?? "--"} Vehicles
    </h2>
  </div>

  <div>
    <p style={{ color: "#94a3b8" }}>
      Average Traffic
    </p>

    <h2 style={{ color: "#4ade80" }}>
      {analytics?.average ?? "--"} Vehicles
    </h2>
  </div>

  <div>
    <p style={{ color: "#94a3b8" }}>
      Next Hour Forecast
    </p>

    <h2 style={{ color: "#f59e0b" }}>
      {analytics?.forecast ?? "--"} Vehicles
    </h2>
  </div>
</div>

   {/* AI OPERATIONS ADVISOR */}

<div
  style={{
    marginTop: "30px",
    background:
      "linear-gradient(145deg,#111827,#0f172a)",
    border:
      "1px solid rgba(255,255,255,0.08)",
    borderRadius: "18px",
    padding: "25px"
  }}
>
  <h2
    style={{
      marginBottom: "20px"
    }}
  >
    🧠 AI Operations Advisor
  </h2>

  <div
    style={{
      display: "grid",
      gridTemplateColumns:
        "repeat(4,1fr)",
      gap: "20px"
    }}
  >

    <div>
      <p
        style={{
          color: "#94a3b8",
          marginBottom: "10px"
        }}
      >
        Forecast Vehicles
      </p>

      <h1
        style={{
          color: "#22d3ee",
          margin: 0
        }}
      >
        {insights?.forecast || 0}
      </h1>
    </div>

    <div>
      <p
        style={{
          color: "#94a3b8",
          marginBottom: "10px"
        }}
      >
        Confidence
      </p>

      <h1
        style={{
          color: "#4ade80",
          margin: 0
        }}
      >
        {insights?.confidence || 0}%
      </h1>
    </div>

    <div>
      <p
        style={{
          color: "#94a3b8",
          marginBottom: "10px"
        }}
      >
        Risk Level
      </p>

      <h1
        style={{
          color:
            insights?.risk === "HIGH"
              ? "#ef4444"
              : insights?.risk === "MEDIUM"
              ? "#f59e0b"
              : "#22c55e",
          margin: 0
        }}
      >
        {insights?.risk || "LOW"}
      </h1>
    </div>

    <div>
      <p
        style={{
          color: "#94a3b8",
          marginBottom: "10px"
        }}
      >
        Recommendation
      </p>

      <h3
        style={{
          color: "#cbd5e1",
          margin: 0
        }}
      >
        {insights?.recommendation ||
          "Maintain Current Operations"}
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
        borderRadius: "18px",
        padding: "30px",
        height: "150px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between"
      }}
    >

      <p
        style={{
          color: "#94a3b8",
          fontSize: "13px",
          letterSpacing: "1px",
          fontWeight: "600"
        }}
      >
        {title}
      </p>

      <h2
        style={{
          color: color,
          fontSize: "42px",
          margin: 0
        }}
      >
        {value}
      </h2>

    </div>
  );
}

export default FleetOpsSummary;