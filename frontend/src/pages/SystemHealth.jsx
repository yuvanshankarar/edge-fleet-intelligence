import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function SystemHealth() {

  const [health, setHealth] = useState(null);

  useEffect(() => {

    const fetchHealth = async () => {

      try {

        const res = await api.get("/health");

        setHealth(res.data);

      } catch (err) {

        console.error("Health Error:", err);

      }

    };

    fetchHealth();

    const interval = setInterval(fetchHealth, 5000);

    return () => clearInterval(interval);

  }, []);

  if (!health) {

    return (
      <>
        <Header />
        <div
          style={{
            padding: "40px",
            color: "white",
            fontSize: "24px"
          }}
        >
          Loading System Health...
        </div>
      </>
    );

  }

  const services = [

    {
      name: "YOLO Inference Engine",
      status: health.yolo_status
    },

    {
      name: "XGBoost Prediction Engine",
      status: health.xgboost_status
    },

    {
      name: "Camera Mesh",
      status: health.camera_mesh
    }

  ];

  return (

    <>
      <Header />

      <div style={{ padding: "35px" }}>

        <h1
          style={{
            color: "white",
            fontSize: "48px",
            marginBottom: "30px"
          }}
        >
          ❤️ System Health
        </h1>

        {/* KPI Cards */}

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(5,1fr)",
            gap: "20px"
          }}
        >

          <MetricCard
            title="CPU Usage"
            value={`${health.cpu}%`}
            color="#38bdf8"
          />

          <MetricCard
            title="Memory Usage"
            value={`${health.memory}%`}
            color="#f59e0b"
          />

          <MetricCard
            title="Storage"
            value={health.storage}
            color="#8b5cf6"
          />

          <MetricCard
            title="Network"
            value={health.uplink}
            color="#06b6d4"
          />

          <MetricCard
            title="Uptime"
            value={health.uptime}
            color="#22c55e"
          />

        </div>

        {/* Services */}

        <div
          style={{
            marginTop: "35px",
            display: "flex",
            flexDirection: "column",
            gap: "18px"
          }}
        >

          {services.map((service, index) => (

            <div
              key={index}
              style={{
                background:
                  "linear-gradient(145deg,#111827,#0f172a)",

                border:
                  "1px solid rgba(255,255,255,0.08)",

                borderRadius: "18px",

                padding: "22px",

                display: "flex",

                justifyContent: "space-between",

                alignItems: "center"
              }}
            >

              <div>

                <div
                  style={{
                    color: "white",
                    fontSize: "20px",
                    fontWeight: "600"
                  }}
                >
                  {service.name}
                </div>

              </div>

              <div
                style={{
                  color:

                    service.status === "HEALTHY"

                      ? "#22c55e"

                      : service.status.includes("Online")

                      ? "#06b6d4"

                      : "#f59e0b",

                  fontWeight: "bold",

                  fontSize: "18px"
                }}
              >

                ● {service.status}

              </div>

            </div>

          ))}

        </div>

      </div>

    </>

  );

}

function MetricCard({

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

        padding: "25px",

        minHeight: "150px",

        display: "flex",

        flexDirection: "column",

        justifyContent: "center"

      }}
    >

      <div
        style={{
          color: "#94a3b8",
          fontSize: "18px",
          marginBottom: "15px"
        }}
      >
        {title}
      </div>

      <div
        style={{
          color,
          fontSize: "42px",
          fontWeight: "bold"
        }}
      >
        {value}
      </div>

    </div>

  );

}

export default SystemHealth;