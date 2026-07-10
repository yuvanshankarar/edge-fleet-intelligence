import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function DecisionSimulator() {

  const [simulation, setSimulation] =
    useState(null);

  useEffect(() => {

    const fetchSimulation = async () => {

      try {

        const res =
          await api.get(
            "/simulation"
          );

        setSimulation(
          res.data
        );

      } catch (err) {

        console.error(
          "Simulation Error:",
          err
        );

      }

    };

    fetchSimulation();

    const interval =
      setInterval(
        fetchSimulation,
        5000
      );

    return () =>
      clearInterval(
        interval
      );

  }, []);

  if (!simulation) {

    return (
      <>
        <Header />
        <h2>
          Loading simulation...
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
      🧠 AI Decision Simulator
    </h1>

    <div
      style={{
        display: "grid",
        gridTemplateColumns: "1fr 1fr",
        gap: "20px"
      }}
    >

      <ScenarioCard
        title="Scenario A"
       action={
        simulation?.scenario_a?.action
          }
        
        waiting={
          `${simulation?.scenario_a?.waiting_reduction}% Reduction`
        }
        fuel={
          `${simulation?.scenario_a?.fuel_reduction}% Reduction`
        }
       savings={
  `₹${simulation?.scenario_a?.saving}`
}
        
        color="#22c55e"
      />

      <ScenarioCard
        title="Scenario B"
        action={
          simulation?.scenario_b?.title
        }
        waiting={
          `${simulation?.scenario_b?.waiting_increase}% Increase`
        }
        fuel={
          `${simulation?.scenario_b?.fuel_increase}% Increase`
        }
        savings={
          `₹${simulation?.scenario_b?.revenue_risk}`
        }
        color="#ef4444"
      />

    </div>

    {/* AI Recommendation */}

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
        🤖 AI Recommendation
      </h2>

      <h3
        style={{
          color: "#22c55e",
          marginTop: "15px"
        }}
      >
        Recommended:
        {" "}
        {simulation?.scenario_a?.action}
      </h3>

      <p
        style={{
          color: "#cbd5e1",
          lineHeight: "1.8"
        }}
      >
        Based on the current yard
        simulation, AI recommends
        opening an additional bay.

        This is expected to reduce
        waiting time by

        <strong>
          {" "}
          {simulation?.scenario_a?.waiting_reduction}%
        </strong>

        , reduce fuel waste by

        <strong>
          {" "}
          {simulation?.scenario_a?.fuel_reduction}%
        </strong>

        , and generate estimated
        savings of

        <strong>
          {" "}
          ₹{simulation?.scenario_a?.saving}
        </strong>

        .

        This action improves yard
        throughput and reduces
        congestion risk during
        peak vehicle inflow.
      </p>
    </div>

  </>
);

}

function ScenarioCard({
  title,
  action,
  waiting,
  fuel,
  savings,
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
        padding: "25px"
      }}
    >

      <h2
        style={{
          marginBottom: "15px"
        }}
      >
        {title}
      </h2>

      <p>
        <strong>Action:</strong>
        {" "}
        {action}
      </p>

      <p>
        <strong>Waiting Impact:</strong>
        {" "}
        {waiting}
      </p>

      <p>
        <strong>Fuel Impact:</strong>
        {" "}
        {fuel}
      </p>

      <h3
        style={{
          color,
          marginTop: "20px"
        }}
      >
        {savings}
      </h3>

    </div>
  );

}

export default DecisionSimulator;