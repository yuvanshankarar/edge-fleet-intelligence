import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function VehicleDetection() {

  const [stats, setStats] =
    useState(null);

  useEffect(() => {

    const fetchStats =
      async () => {

        try {

          const res =
            await api.get(
              "/vehicle-stats"
            );

          setStats(
            res.data
          );

        } catch (err) {

          console.error(
            "Vehicle Stats Error:",
            err
          );

        }

      };

    fetchStats();

    const interval =
      setInterval(
        fetchStats,
        5000
      );

    return () =>
      clearInterval(
        interval
      );

  }, []);

  return (
    <>
      <Header />

      <h1
        style={{
          marginBottom: "20px"
        }}
      >
        Vehicle Detection
      </h1>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "2fr 1fr",
          gap: "20px"
        }}
      >

        {/* LIVE CAMERA FEED */}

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

          <h3>
            📹 Gate Camera Feed
          </h3>

          <div
            style={{
              height: "500px",
              marginTop: "20px",
              borderRadius: "16px",
              overflow: "hidden",
              border:
                "1px solid #1e293b",
              background:
                "#020617"
            }}
          >

            <img
              src="http://localhost:8000/video-feed"
              alt="YOLO Feed"
              style={{
                width: "100%",
                height: "100%",
                objectFit: "cover"
              }}
            />

          </div>

        </div>

        {/* LIVE DETECTION STATS */}

        <div
          style={{
            display: "flex",
            flexDirection: "column",
            gap: "20px"
          }}
        >

          <StatCard
            title="Active Vehicles"
            value={
              stats?.active_vehicles
              ?? 0
            }
            color="#22d3ee"
          />

          <StatCard
            title="Unique Vehicles"
            value={
              stats?.unique_vehicles
              ?? 0
            }
            color="#4ade80"
          />

          <StatCard
            title="Average Dwell"
            value={
              `${stats?.average_dwell ?? 0}s`
            }
            color="#f59e0b"
          />

          <StatCard
            title="Congestion"
            value={
              stats?.congestion
              ?? "LOW"
            }
            color={
              stats?.congestion === "HIGH"
                ? "#ef4444"
                : stats?.congestion === "MEDIUM"
                ? "#f59e0b"
                : "#22c55e"
            }
          />

        </div>

      </div>

      {/* EXTRA ANALYTICS */}

      <div
        style={{
          marginTop: "25px",
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "20px"
        }}
      >

        <StatCard
          title="Occupied Slots"
          value={
            stats?.occupied_slots
            ?? 0
          }
          color="#38bdf8"
        />

        <StatCard
          title="Free Slots"
          value={
            stats?.free_slots
            ?? 0
          }
          color="#22c55e"
        />

        <StatCard
          title="Utilization"
          value={
            `${stats?.utilization ?? 0}%`
          }
          color="#f59e0b"
        />

        <StatCard
          title="Max Dwell"
          value={
            `${stats?.max_dwell ?? 0}s`
          }
          color="#ef4444"
        />

      </div>

    </>
  );

}

function StatCard({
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
          color: "#94a3b8",
          marginBottom: "15px"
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

export default VehicleDetection;