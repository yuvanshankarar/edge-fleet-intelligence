import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function YardDigitalTwin() {

  const [yard, setYard] =
    useState(null);

  useEffect(() => {

    const fetchTwin = async () => {

      try {

        const res =
          await api.get(
            "/digital-twin"
          );

        setYard(
          res.data
        );

      } catch (err) {

        console.error(
          "Digital Twin Error:",
          err
        );

      }

    };

    fetchTwin();

    const interval =
      setInterval(
        fetchTwin,
        5000
      );

    return () =>
      clearInterval(
        interval
      );

  }, []);

  if (!yard) {

    return (
      <>
        <Header />
        <h2>
          Loading Digital Twin...
        </h2>
      </>
    );

  }

  return (
    <>
      <Header />

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "3fr 1fr",
          gap: "25px"
        }}
      >

        {/* LEFT PANEL */}

        <div
          style={{
            background:
              "linear-gradient(145deg,#111827,#0f172a)",
            border:
              "1px solid rgba(255,255,255,0.08)",
            borderRadius: "20px",
            padding: "25px"
          }}
        >

          <div
            style={{
              display: "flex",
              justifyContent:
                "space-between",
              alignItems: "center"
            }}
          >

            <div>

              <h2>
                🏭 Yard Digital Twin
              </h2>

              <p
                style={{
                  color: "#94a3b8"
                }}
              >
                Live Yard Layout
              </p>

              <div
                style={{
                  display: "flex",
                  gap: "25px",
                  marginTop: "15px"
                }}
              >

                <div>
                  🚚 Vehicles:
                  {" "}
                  {yard.vehicles}
                </div>

                <div>
                  📊 Utilization:
                  {" "}
                  {yard.utilization}%
                </div>

                <div>
                  ⚠ Congestion:
                  {" "}
                  {yard.congestion}
                </div>

              </div>

            </div>

            <div
              style={{
                display: "flex",
                gap: "10px"
              }}
            >

              <StatusPill
                color="#22c55e"
                text={`${yard.bays.filter(
                  b =>
                    b.status ===
                    "Available"
                ).length} AVAILABLE`}
              />

              <StatusPill
                color="#38bdf8"
                text={`${yard.bays.filter(
                  b =>
                    b.status ===
                    "Occupied"
                ).length} OCCUPIED`}
              />

              <StatusPill
                color="#f59e0b"
                text={`${yard.bays.filter(
                  b =>
                    b.status ===
                    "Delayed"
                ).length} DELAYED`}
              />

            </div>

          </div>

          <div
            style={{
              marginTop: "30px",
              padding: "15px",
              borderRadius: "12px",
              background: "#0f172a",
              color: "#22d3ee",
              fontWeight: "bold"
            }}
          >
            ⬅ GATE-IN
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

            {yard.bays.map(
              (bay) => (
                <BayCard
                  key={bay.id}
                  bay={bay}
                />
              )
            )}

          </div>

          <div
            style={{
              marginTop: "30px",
              background: "#0f172a",
              border:
                "1px dashed #334155",
              borderRadius: "16px",
              padding: "20px",
              textAlign: "center"
            }}
          >
            🚚 STAGING / PARKING AREA
          </div>

          <div
            style={{
              marginTop: "25px",
              color: "#4ade80",
              textAlign: "right",
              fontWeight: "bold"
            }}
          >
            GATE-OUT ➡
          </div>

        </div>

        {/* RIGHT PANEL */}

        <div
          style={{
            background:
              "linear-gradient(145deg,#111827,#0f172a)",
            border:
              "1px solid rgba(255,255,255,0.08)",
            borderRadius: "20px",
            padding: "25px"
          }}
        >

          <h2>
            Live Yard Status
          </h2>

          <p
            style={{
              color:
                yard.congestion ===
                "HIGH"
                  ? "#ef4444"
                  : yard.congestion ===
                    "MEDIUM"
                  ? "#f59e0b"
                  : "#22c55e"
            }}
          >
            {yard.congestion}
          </p>

          <hr
            style={{
              border:
                "1px solid #1e293b"
            }}
          />

          <DetailRow
            label="Vehicles"
            value={yard.vehicles}
          />

          <DetailRow
            label="Utilization"
            value={`${yard.utilization}%`}
          />

          <DetailRow
            label="Available Bays"
            value={
              yard.bays.filter(
                b =>
                  b.status ===
                  "Available"
              ).length
            }
          />

          <DetailRow
            label="Occupied Bays"
            value={
              yard.bays.filter(
                b =>
                  b.status ===
                  "Occupied"
              ).length
            }
          />

          <DetailRow
            label="Delayed Bays"
            value={
              yard.bays.filter(
                b =>
                  b.status ===
                  "Delayed"
              ).length
            }
          />

          <button
            style={{
              marginTop: "20px",
              width: "100%",
              background:
                "#06b6d4",
              color: "white",
              border: "none",
              padding: "12px",
              borderRadius: "12px",
              cursor: "pointer"
            }}
          >
            Refresh Twin
          </button>

        </div>

      </div>
    </>
  );
}

function StatusPill({
  color,
  text
}) {

  return (
    <div
      style={{
        background:
          `${color}20`,
        border:
          `1px solid ${color}`,
        color,
        padding: "8px 12px",
        borderRadius: "999px",
        fontWeight: "bold"
      }}
    >
      {text}
    </div>
  );

}

function BayCard({
  bay
}) {

  let color = "#38bdf8";

  if (
    bay.status ===
    "Available"
  )
    color = "#22c55e";

  if (
    bay.status ===
    "Delayed"
  )
    color = "#f59e0b";

  return (
    <div
      style={{
        border:
          `1px solid ${color}`,
        borderRadius: "16px",
        padding: "20px",
        background: "#0f172a"
      }}
    >

      <h3>
        {bay.id}
      </h3>

      <p
        style={{
          color,
          fontWeight: "bold"
        }}
      >
        {bay.status}
      </p>

      <p>
        {bay.truck}
      </p>

    </div>
  );

}

function DetailRow({
  label,
  value
}) {

  return (
    <div
      style={{
        display: "flex",
        justifyContent:
          "space-between",
        marginTop: "15px"
      }}
    >

      <span
        style={{
          color: "#94a3b8"
        }}
      >
        {label}
      </span>

      <span>
        {value}
      </span>

    </div>
  );

}

export default YardDigitalTwin;