import { useEffect, useState } from "react";
import Header from "../components/Header";
import api from "../services/api";

function BusinessImpact() {

  const [impact, setImpact] =
    useState(null);

  useEffect(() => {

    const fetchImpact = () => {

      api
        .get("/impact")
        .then((res) => {

          setImpact(res.data);

        })
        .catch(console.error);

    };

    fetchImpact();

    const interval = setInterval(
      fetchImpact,
      5000
    );

    return () =>
      clearInterval(interval);

  }, []);

  if (!impact) {

    return (
      <>
        <Header />
        <h2>
          Loading impact data...
        </h2>
      </>
    );

  }

  return (
    <>
      <Header />

      <h1>
        💰 Business Impact Analyzer
      </h1>

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(3,1fr)",
          gap: "20px",
          marginTop: "20px"
        }}
      >

        <Card
          title="Active Vehicles"
          value={impact.vehicles}
          color="#38bdf8"
        />

        <Card
          title="Waiting Cost"
          value={`₹${impact.waiting_cost.toLocaleString()}`}
          color="#ef4444"
        />

        <Card
          title="Fuel Loss"
          value={`${impact.fuel_loss} L`}
          color="#f59e0b"
        />

        <Card
          title="Revenue Risk"
          value={`₹${impact.revenue_risk.toLocaleString()}`}
          color="#dc2626"
        />

        <Card
          title="Throughput"
          value={`${impact.throughput}%`}
          color="#22c55e"
        />

        <Card
          title="SLA Risk"
          value={impact.sla_risk}
          color={
            impact.sla_risk === "LOW"
              ? "#22c55e"
              : impact.sla_risk === "MEDIUM"
              ? "#f59e0b"
              : "#ef4444"
          }
        />

      </div>

      <div
        style={{
          marginTop: "30px",
          background:
            "linear-gradient(145deg,#111827,#0f172a)",
          border:
            "1px solid rgba(255,255,255,0.08)",
          borderRadius: "20px",
          padding: "25px"
        }}
      >
        <h2>
          Operational Intelligence
        </h2>

        <p>
          Current congestion level:
          <strong>
            {" "}
            {impact.congestion}
          </strong>
        </p>

        <p>
          Estimated idle fuel loss:
          <strong>
            {" "}
            {impact.fuel_loss} L
          </strong>
        </p>

        <p>
          Estimated CO₂ impact:
          <strong>
            {" "}
            {impact.co2} Kg
          </strong>
        </p>

        <p>
          Revenue exposure due to yard conditions:
          <strong>
            {" "}
            ₹{impact.revenue_risk.toLocaleString()}
          </strong>
        </p>

        <p>
          Current throughput efficiency:
          <strong>
            {" "}
            {impact.throughput}%
          </strong>
        </p>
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

      <h2
        style={{
          color
        }}
      >
        {value}
      </h2>
    </div>
  );
}

export default BusinessImpact;