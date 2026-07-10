import { useState } from "react";

export default function Login({ onLogin, onSwitch }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = async () => {
    const response = await fetch("http://127.0.0.1:8000/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        username,
        password,
      }),
    });

    const data = await response.json();

    if (data.access_token) {
      localStorage.setItem(
        "token",
        data.access_token
      );

      onLogin();
    } else {
      alert("Invalid Credentials");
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
          padding: "40px",
          borderRadius: "20px",
          background: "#0f172a",
          width: "350px",
        }}
      >
        <h1>🚚 Fleet Login</h1>

        <input
          placeholder="Username"
          value={username}
          onChange={(e) =>
            setUsername(e.target.value)
          }
          style={{
            width: "100%",
            marginBottom: "15px",
            padding: "10px",
          }}
        />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) =>
            setPassword(e.target.value)
          }
          style={{
            width: "100%",
            marginBottom: "15px",
            padding: "10px",
          }}
        />

        <button
          onClick={handleLogin}
          style={{
            width: "100%",
            padding: "12px",
          }}
        >
          Login
        </button>

        <p
  style={{
    marginTop: "15px",
    textAlign: "center",
    color: "#38bdf8",
    cursor: "pointer",
  }}
  onClick={onSwitch}
>
  Create Account
</p>
      </div>
    </div>
  );
}