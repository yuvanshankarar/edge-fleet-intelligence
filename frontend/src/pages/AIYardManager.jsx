import { useState, useEffect } from "react";
import Header from "../components/Header";
import api from "../services/api";

function AIYardManager() {

  const [data, setData] =
  useState(null);

const [gateLive, setGateLive] =
  useState(null);

const [gateControl, setGateControl] =
  useState({
    total_entries: 0,
    entries: []
  });


// ======================================
// NORMAL API POLLING
// ======================================

useEffect(() => {

  const fetchData = async () => {

    try {

      const yardRes =
        await api.get(
          "/yard-manager"
        );

      setData(
        yardRes.data
      );

     
  const token =
  localStorage.getItem("token");



const gateRes =
  await api.get(
    "/gate-control",
    {
      headers: {
        Authorization:
          `Bearer ${token}`
      }
    }
  );

      setGateControl(
        gateRes.data
      );

    } catch (err) {

      console.error(
        "AI Yard Manager Error:",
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


// ======================================
// LIVE WEBSOCKET
// ======================================
/*
useEffect(() => {

  const socket =
    new WebSocket(
      "ws://localhost:8000/ws"
    );

  socket.onopen = () => {

    console.log(
      "WebSocket Connected"
    );

    socket.send(
      "connect"
    );

  };

  socket.onmessage = (event) => {

    const liveData =
      JSON.parse(
        event.data
      );

    console.log(
      "LIVE EVENT:",
      liveData
    );

    setGateLive(
      liveData
    );

  };

  socket.onerror = (error) => {

    console.error(
      "WebSocket Error:",
      error
    );

  };

  socket.onclose = () => {

    console.log(
      "WebSocket Closed"
    );

  };

  return () => {

    socket.close();

  };

}, []);
*/

  if (!data) {

    return (
      <>
        <Header />
        <h2>Loading AI Yard Manager...</h2>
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
        🤖 AI Yard Manager
      </h1>

      {/* LIVE STATUS */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(3,1fr)",
          gap: "20px",
          marginBottom: "20px"
        }}
      >

        <MetricCard
          title="VEHICLES"
          value={data.vehicles}
        />

        <MetricCard
          title="UTILIZATION"
          value={`${data.utilization}%`}
        />

        <MetricCard
          title="CONGESTION"
          value={data.congestion}
        />

      </div>

      {/* OPERATIONS KPIs */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "20px",
          marginBottom: "25px"
        }}
      >

        <MetricCard
          title="WAITING QUEUE"
          value={data.waiting_queue}
        />

        <MetricCard
          title="AVG DWELL"
          value={`${data.avg_dwell} min`}
        />

        <MetricCard
          title="AVAILABLE BAYS"
          value={data.available_bays}
        />

        <MetricCard
          title="CREWS AVAILABLE"
          value={data.crews_available}
        />

      </div>

      {/* AI RECOMMENDATION */}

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
          🧠 AI Recommendation
        </h2>

        <h3
          style={{
            color: "#22c55e",
            marginTop: "15px"
          }}
        >
          {data.recommendation}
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

          <MetricCard
            title="PREDICTED CONGESTION"
            value={
              data.predicted_congestion
            }
          />

          <MetricCard
            title="WAIT REDUCTION"
            value="35%"
          />

          <MetricCard
            title="THROUGHPUT GAIN"
            value={`+${data.throughput_gain}%`}
          />

        </div>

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

  <div
    style={{
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      marginBottom: "15px"
    }}
  >

    <h2>
      📷 Gate-In Camera
    </h2>

    <div
      style={{
        color: "#22c55e",
        fontWeight: "bold"
      }}
    >
      LIVE ANPR
    </div>

  </div>

  <div
    style={{
      borderRadius: "16px",
      overflow: "hidden",
      border: "1px solid #1e293b"
    }}
  >

    <img
  src="http://localhost:8000/gate-camera-feed"
  alt="Gate Camera"
  style={{
    width: "100%",
    height: "280px",
    objectFit: "cover"
  }}
/>

  </div>

 {gateLive && (

  <div
    style={{
      marginTop: "20px",
      background: "rgba(255,255,255,0.03)",
      borderRadius: "16px",
      padding: "20px"
    }}
  >

    <table
      style={{
        width: "100%",
        borderCollapse: "collapse"
      }}
    >

      <tbody>

        <tr>
          <td style={{padding:"10px"}}>
            <strong>Plate</strong>
          </td>

          <td style={{padding:"10px"}}>
            {gateLive.plate}
          </td>
        </tr>

        <tr>
          <td style={{padding:"10px"}}>
            <strong>Status</strong>
          </td>

          <td
            style={{
              padding:"10px",
              color:"#4ade80",
              fontWeight:"bold"
            }}
          >
            {gateLive.status}
          </td>
        </tr>

        <tr>
          <td style={{padding:"10px"}}>
            <strong>Assigned Bay</strong>
          </td>

          <td style={{padding:"10px"}}>
            {gateLive.bay}
          </td>
        </tr>

        <tr>
          <td style={{padding:"10px"}}>
            <strong>Crew</strong>
          </td>

          <td style={{padding:"10px"}}>
            {gateLive.crew}
          </td>
        </tr>

        <tr>
          <td style={{padding:"10px"}}>
            <strong>Time</strong>
          </td>

          <td style={{padding:"10px"}}>
            {gateLive.time}
          </td>
        </tr>

      </tbody>

    </table>

  </div>

)}

</div>
 

     <div
  style={{
    marginTop: "30px",
    background:
      "linear-gradient(145deg,#111827,#0f172a)",
    border:
      "1px solid rgba(255,255,255,0.08)",
    borderRadius: "20px",
    padding: "25px",
    marginBottom: "25px"
  }}
>

  <div
    style={{
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      marginBottom: "20px"
    }}
  >

    <h2>
      🚪 Smart Gate Control (ANPR)
    </h2>

    <div
      style={{
        background: "#14532d",
        color: "#4ade80",
        padding: "8px 14px",
        borderRadius: "12px",
        fontWeight: "bold"
      }}
    >
      {data.approved_today} Approved Today
    </div>

  </div>

  <table
    style={{
      width: "100%",
      borderCollapse: "collapse"
    }}
  >

    <thead>

      <tr
        style={{
          color: "#94a3b8",
          textAlign: "left"
        }}
      >
        <th style={{ padding: "12px" }}>
          Plate
        </th>

        <th style={{ padding: "12px" }}>
          Bay
        </th>

        <th style={{ padding: "12px" }}>
          Crew
        </th>

        <th style={{ padding: "12px" }}>
          Status
        </th>

        <th style={{ padding: "12px" }}>
          Entry Time
        </th>
      </tr>

    </thead>

    <tbody>

      {gateControl.entries.map(
        (entry, index) => (

          <tr
            key={index}
            style={{
              borderTop:
                "1px solid rgba(255,255,255,0.08)"
            }}
          >

            <td
              style={{
                padding: "14px",
                fontWeight: "bold"
              }}
            >
              {entry.plate}
            </td>

            <td
              style={{
                padding: "14px"
              }}
            >
              {entry.bay}
            </td>

            <td
              style={{
                padding: "14px"
              }}
            >
              {
                data.approved_vehicles?.find(
                 v => v.plate === entry.plate
             )?.crew || "-"
              }
            </td>

            <td
              style={{
                padding: "14px"
              }}
            >

              <span
                style={{
                  background:
                    "#14532d",
                  color:
                    "#4ade80",
                  padding:
                    "6px 12px",
                  borderRadius:
                    "12px",
                  fontWeight:
                    "bold"
                }}
              >
                {entry.status}
              </span>

            </td>

            <td
              style={{
                padding: "14px"
              }}
            >
              {entry.time}
            </td>

          </tr>

        )
      )}

    </tbody>

  </table>

</div>

      {/* DOCK ASSIGNMENTS */}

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

        <div
          style={{
            display: "flex",
            justifyContent:
              "space-between",
            marginBottom: "20px"
          }}
        >

          <h2>
            Dock Assignment Recommendations
          </h2>

          <div
            style={{
              color: "#22c55e",
              fontWeight: "bold"
            }}
          >
            ✨ AI ACTIVE
          </div>

        </div>

        {data.recommendations.map(
          (r, index) => (

            <div
              key={index}
              style={{
                border:
                  "1px solid rgba(255,255,255,0.08)",
                borderRadius: "16px",
                padding: "20px",
                marginBottom: "15px",
                display: "flex",
                justifyContent:
                  "space-between",
                alignItems: "center"
              }}
            >

              <div>

                <h3>
                  {r.priority}
                  {" • "}
                  {r.vehicle}
                </h3>

                <p>
                  Cargo: {r.cargo}
                </p>

                <p>
                  ETA: {r.eta}
                </p>

              </div>

              <div>

                <h2>
                  ➜ {r.bay}
                </h2>

                <p>
                  {r.handler}
                </p>

              </div>

              <div>

                <h3
                  style={{
                    color: "#22c55e"
                  }}
                >
                  {r.confidence}%
                </h3>

                <button
                  style={approveBtn}
                >
                  APPROVE
                </button>

                <button
                  style={overrideBtn}
                >
                  OVERRIDE
                </button>

              </div>

            </div>

          )
        )}

      </div>

      {/* ANALYTICS */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "1fr 1fr",
          gap: "20px"
        }}
      >

        <div style={panel}>

          <h2>
            Policy Reasoning Trace
          </h2>

          <ul>

            <li>
              Vehicle priority evaluated
            </li>

            <li>
              Bay availability checked
            </li>

            <li>
              Crew allocation optimized
            </li>

            <li>
              Dwell prediction generated
            </li>

            <li>
              Utility score maximized
            </li>

          </ul>

        </div>

        <div style={panel}>

          <h2>
            Live Yard Status
          </h2>

          <p>
            Vehicles:
            {" "}
            {data.vehicles}
          </p>

          <p>
            Queue:
            {" "}
            {data.waiting_queue}
          </p>

          <p>
            Available Bays:
            {" "}
            {data.available_bays}
          </p>

          <p>
            Congestion:
            {" "}
            {data.congestion}
          </p>

          <p>
            Recommendation:
            {" "}
            {data.recommendation}
          </p>

        </div>

      </div>

    </>
  );

}

function MetricCard({
  title,
  value
}) {

  return (
    <div style={panel}>

      <p
        style={{
          color: "#94a3b8"
        }}
      >
        {title}
      </p>

      <h2
  style={{
    fontSize: "42px",
    overflow: "hidden",
    textOverflow: "ellipsis",
    whiteSpace: "nowrap"
  }}
>
  {value}
</h2>

    </div>
  );

}

const panel = {

  background:
    "linear-gradient(145deg,#111827,#0f172a)",

  border:
    "1px solid rgba(255,255,255,0.08)",

  borderRadius: "20px",

  padding: "20px"

};

const approveBtn = {

  background: "#22c55e",

  border: "none",

  color: "white",

  padding: "10px 16px",

  borderRadius: "10px",

  cursor: "pointer",

  display: "block",

  marginTop: "10px",

  width: "120px"

};

const overrideBtn = {

  background: "#ef4444",

  border: "none",

  color: "white",

  padding: "10px 16px",

  borderRadius: "10px",

  cursor: "pointer",

  display: "block",

  marginTop: "10px",

  width: "120px"

};

export default AIYardManager;