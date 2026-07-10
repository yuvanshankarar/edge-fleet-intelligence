import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function BayOptimizer() {

  const [data, setData] =
    useState(null);

  useEffect(() => {

    const fetchData = async () => {

      try {

        const res =
          await api.get(
            "/bay-optimizer"
          );

        setData(
          res.data
        );

      } catch (err) {

        console.error(
          "Optimizer Error:",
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
          Loading Optimizer...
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
      🎯 AI Bay Optimizer
    </h1>

    {/* TOP METRICS */}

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
        title="AVAILABLE BAYS"
        value={data.available_bays}
        color="#22c55e"
      />

      <Card
        title="AVAILABLE CREWS"
        value={data.available_crews}
        color="#38bdf8"
      />

      <Card
        title="WAITING VEHICLES"
        value={data.waiting_queue}
        color="#f59e0b"
      />

      <Card
        title="PREDICTED CONGESTION"
        value={data.predicted_congestion}
        color={
          data.predicted_congestion ===
          "CRITICAL"
            ? "#ef4444"
            : "#f59e0b"
        }
      />
    </div>

    {/* RECOMMENDATIONS */}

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
        🚚 Bay Assignment Recommendations
      </h2>

      <table
        style={{
          width: "100%",
          marginTop: "20px"
        }}
      >
        <thead>
          <tr>
            <th>Vehicle</th>
            <th>Bay</th>
            <th>Crew</th>
            <th>Priority</th>
            <th>ETA</th>
          </tr>
        </thead>

        <tbody>

          {data.recommendations.map(
            (item, index) => (

              <tr key={index}>
                <td>{item.vehicle}</td>

                <td>{item.bay}</td>

                <td>{item.crew}</td>

                <td>{item.priority}</td>

                <td>
                  {item.eta} min
                </td>
              </tr>

            )
          )}

        </tbody>
      </table>
    </div>

    {/* AI RECOMMENDATION */}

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
        🧠 AI Recommendation
      </h2>

      <h3
        style={{
          color: "#22c55e",
          marginTop: "15px"
        }}
      >
        {data.ai_action}
      </h3>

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
          title="WAITING REDUCTION"
          value={`${data.benefit_waiting}%`}
          color="#22c55e"
        />

        <Card
          title="FUEL SAVINGS"
          value={`${data.benefit_fuel}%`}
          color="#38bdf8"
        />

        <Card
          title="THROUGHPUT GAIN"
          value={`${data.benefit_throughput}%`}
          color="#f59e0b"
        />
      </div>
    </div>

  </>
);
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
          color: "#94a3b8",
          marginBottom: "10px"
        }}
      >
        {title}
      </p>

      <h2
        style={{
          color,
          margin: 0
        }}
      >
        {value}
      </h2>

    </div>

  );

}
}

export default BayOptimizer;