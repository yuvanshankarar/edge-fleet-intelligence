function Header() {

  const currentTime =
    new Date().toLocaleTimeString();

  return (
    <div
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        marginBottom: "30px",
        paddingBottom: "20px",
        borderBottom: "1px solid #1e293b",
      }}
    >
      {/* Left Side */}
      <div>
        <p
          style={{
            color: "#64748b",
            fontSize: "12px",
            letterSpacing: "2px",
            marginBottom: "5px",
          }}
        >
          MODULE
        </p>

        <h1
          style={{
            margin: 0,
            fontSize: "38px",
            fontWeight: "700",
          }}
        >
          Fleet Ops Summary
        </h1>
      </div>

      {/* Right Side */}
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: "15px",
        }}
      >
        <div
          style={{
            background: "#052e16",
            color: "#4ade80",
            padding: "10px 18px",
            borderRadius: "999px",
            border: "1px solid #166534",
            fontWeight: "600",
          }}
        >
          ● ALL SYSTEMS NOMINAL
        </div>

        <div
          style={{
            background: "#111827",
            border: "1px solid #334155",
            padding: "10px 16px",
            borderRadius: "12px",
            color: "#e2e8f0",
            fontWeight: "600",
          }}
        >
          YARD-01 • MUMBAI-W
        </div>

        <div
          style={{
            background: "#0f172a",
            border: "1px solid #334155",
            padding: "10px 16px",
            borderRadius: "12px",
            color: "#22d3ee",
            fontWeight: "700",
          }}
        >
          {currentTime}
        </div>
      </div>
    </div>
  );
}

export default Header;