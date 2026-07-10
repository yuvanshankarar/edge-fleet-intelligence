import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function SustainabilityLedger() {

  const [data, setData] = useState(null);

  useEffect(() => {

    const fetchData = () => {

      api
        .get("/sustainability")
        .then((res) => {

          setData(res.data);

        })
        .catch((err) => {

          console.error(
            "Sustainability Error:",
            err
          );

        });

    };

    fetchData();

    const interval = setInterval(
      fetchData,
      5000
    );

    return () =>
      clearInterval(interval);

  }, []);

  if (!data) {

    return (
      <>
        <Header />
        <h2>Loading sustainability data...</h2>
      </>
    );

  }

  return (
    <>
      <Header />

      <h1>
        🌱 Sustainability Ledger
      </h1>

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "20px",
          marginTop: "20px"
        }}
      >

        <Card
          title="Vehicles"
          value={data.vehicles}
          color="#38bdf8"
        />

        <Card
          title="Fuel Waste"
          value={`${data.fuel_waste} L`}
          color="#22c55e"
        />

        <Card
          title="CO₂ Emissions"
          value={`${data.co2} Kg`}
          color="#f59e0b"
        />

        <Card
          title="ESG Status"
          value={data.esg_status}
          color={
            data.esg_status === "GOOD"
              ? "#22c55e"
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
          Sustainability Insights
        </h2>

        <p>
          Current active vehicles:
          <strong>
            {" "}
            {data.vehicles}
          </strong>
        </p>

        <p>
          Estimated fuel consumption:
          <strong>
            {" "}
            {data.fuel_waste} L
          </strong>
        </p>

        <p>
          Estimated CO₂ emissions:
          <strong>
            {" "}
            {data.co2} Kg
          </strong>
        </p>

        <p>
          Monthly emissions projection:
          <strong>
            {" "}
            {data.monthly_emissions} Kg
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
          color
        }}
      >
        {value}
      </h1>
    </div>
  );
}

export default SustainabilityLedger;