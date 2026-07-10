import { Link } from "react-router-dom";

function Sidebar() {
  const linkStyle = {
    textDecoration: "none",
    color: "#e2e8f0",
    padding: "14px 16px",
    borderRadius: "12px",
    background: "#0f172a",
    display: "block",
    fontSize: "16px",
    fontWeight: "500",
    transition: "0.3s",
  };

  return (
    <div
      style={{
        width: "280px",
        background: "#020817",
        borderRight: "1px solid #1e293b",
        padding: "24px",
        minHeight: "100vh",
      }}
    >
      <h2
        style={{
          color: "#22d3ee",
          marginBottom: "10px",
        }}
      >
        Edge Fleet
      </h2>

      <p
        style={{
          color: "#94a3b8",
          marginBottom: "20px",
        }}
      >
        Intelligence v2.4
      </p>

      <hr
        style={{
          border: "1px solid #1e293b",
          marginBottom: "20px",
        }}
      />

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "12px",
        }}
      >
        <Link style={linkStyle} to="/">
          📊 Fleet Ops Summary
        </Link>

        <Link style={linkStyle} to="/digital-twin">
          🏭 Yard Digital Twin
        </Link>

        <Link style={linkStyle} to="/vehicle-detection">
          🚛 Vehicle Detection
        </Link>

        <Link style={linkStyle} to="/congestion">
          ⚠️ Congestion Engine
        </Link>

        <Link style={linkStyle} to="/yard-manager">
          🤖 AI Yard Manager
        </Link>

        <Link style={linkStyle} to="/bay-optimizer">
          🎯 AI Bay Optimizer
        </Link>

        <Link style={linkStyle}to="/optimization-center">
          🧠 Operations Optimization
        </Link>

        <Link style={linkStyle}to="/fleet-risk">
         🚨 Fleet Risk Radar
        </Link>

        <Link style={linkStyle} to="/drivers">
          👨‍✈️ Driver & Handlers
        </Link>

        <Link style={linkStyle} to="/business-impact">
          💰 Business Impact
        </Link>

        <Link style={linkStyle} to="/decision-simulator">
        🧠 AI Decision Simulator
        </Link>

        <Link style={linkStyle} to="/sustainability">
          🌱 Sustainability Ledger
        </Link>

        <Link style={linkStyle} to="/health">
          ❤️ System Health
        </Link>
      </div>

      <div
        style={{
          marginTop: "40px",
          padding: "16px",
          borderRadius: "16px",
          background: "#0f172a",
          border: "1px solid #1e293b",
        }}
      >
        <div
          style={{
            color: "#4ade80",
            fontWeight: "bold",
          }}
        >
          ● Edge Node Online
        </div>

        <p
          style={{
            color: "#94a3b8",
            marginTop: "10px",
            fontSize: "14px",
          }}
        >
          12 sensors • 4 GPU • 38ms latency
        </p>
      </div>
    </div>
  );
}

export default Sidebar;