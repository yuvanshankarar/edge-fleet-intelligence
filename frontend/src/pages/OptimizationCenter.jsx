import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function OptimizationCenter() {

  const [data, setData] =
    useState(null);

  useEffect(() => {

    const fetchData = async () => {

      try {

        const res =
          await api.get(
            "/optimization-center"
          );

        setData(
          res.data
        );

      } catch (err) {

        console.error(
          "Optimization Error:",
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

  if (!data) {

    return (
      <>
        <Header />
        <h2>
          Loading Optimization Center...
        </h2>
      </>
    );

  }

  return (
    <>
      <Header />

      <h1
        style={{
          marginBottom: "25px"
        }}
      >
        🧠 Operations Optimization Center
      </h1>

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "20px",
          marginBottom: "25px"
        }}
      >
        <Card
          title="VEHICLES"
          value={data.vehicles}
          color="#38bdf8"
        />

        <Card
          title="UTILIZATION"
          value={`${data.utilization}%`}
          color="#22c55e"
        />

        <Card
          title="WAITING TIME"
          value={`${data.waiting_time} min`}
          color="#f59e0b"
        />

        <Card
          title="RISK"
          value={data.risk}
          color={
            data.risk === "HIGH"
              ? "#ef4444"
              : data.risk === "MEDIUM"
              ? "#f59e0b"
              : "#22c55e"
          }
        />
      </div>

      <div
        style={{
          background:
            "linear-gradient(145deg,#111827,#0f172a)",
          border:
            "1px solid rgba(255,255,255,0.08)",
          borderRadius: "20px",
          padding: "25px",
          marginBottom: "25px"
        }}
      >
        <h2>
          🤖 AI Decision
        </h2>

        <h1
          style={{
            color: "#22c55e"
          }}
        >
          {data.action}
        </h1>

        <p>
          Confidence:
          {" "}
          {data.confidence}%
        </p>
      </div>

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(3,1fr)",
          gap: "20px"
        }}
      >
        <Card
          title="WAITING REDUCTION"
          value={`${data.waiting_reduction}%`}
          color="#22c55e"
        />

        <Card
          title="FUEL REDUCTION"
          value={`${data.fuel_reduction}%`}
          color="#38bdf8"
        />

        <Card
          title="THROUGHPUT GAIN"
          value={`${data.throughput_gain}%`}
          color="#f59e0b"
        />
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
        padding: "25px"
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

export default OptimizationCenter;