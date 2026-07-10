import { useState } from "react";

export default function Signup({ onSwitch }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleSignup = async () => {
    const response = await fetch(
      "http://127.0.0.1:8000/signup",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          username,
          password,
        }),
      }
    );

    const data = await response.json();

    if (data.message) {
      alert("Registration Successful");
      onSwitch();
    } else {
      alert(data.error);
    }
  };

  return (
    <div
      style={{
        height: "100vh",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        background: "#020617",
      }}
    >
      <div
        style={{
          width: "350px",
          padding: "40px",
          borderRadius: "20px",
          background: "#0f172a",
        }}
      >
        <h1>🚚 Fleet Signup</h1>

        <input
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          style={{
            width: "100%",
            padding: "10px",
            marginBottom: "15px",
          }}
        />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          style={{
            width: "100%",
            padding: "10px",
            marginBottom: "15px",
          }}
        />

        <button
          onClick={handleSignup}
          style={{
            width: "100%",
            padding: "12px",
          }}
        >
          Sign Up
        </button>

        <p
          style={{
            marginTop: "15px",
            cursor: "pointer",
          }}
          onClick={onSwitch}
        >
          Already have an account? Login
        </p>
      </div>
    </div>
  );
}