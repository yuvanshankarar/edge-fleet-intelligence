import Header from "../components/Header";

function DriversHandlers() {

  const drivers = [
    {
      name: "Ravi Kumar",
      vehicle: "TRK-4012",
      status: "On Site"
    },
    {
      name: "Suresh Patel",
      vehicle: "TRK-2271",
      status: "Loading"
    },
    {
      name: "Arjun Singh",
      vehicle: "TRK-9087",
      status: "Delayed"
    }
  ];

  return (
    <>
      <Header />

      <h1>Driver & Handlers</h1>

      <div
        style={{
          background:
            "linear-gradient(145deg,#111827,#0f172a)",
          border:
            "1px solid rgba(255,255,255,0.08)",
          borderRadius: "20px",
          padding: "20px",
          marginTop: "20px"
        }}
      >
        <table
          style={{
            width: "100%",
            borderCollapse: "collapse"
          }}
        >
          <thead>
            <tr>
              <th>Name</th>
              <th>Vehicle</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            {drivers.map((driver, index) => (
              <tr key={index}>
                <td>{driver.name}</td>
                <td>{driver.vehicle}</td>
                <td>{driver.status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

export default DriversHandlers;