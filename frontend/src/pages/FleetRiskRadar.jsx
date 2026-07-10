import { useEffect, useState } from "react";
import Header from "../components/Header";
import api from "../services/api";

function FleetRiskRadar() {

  const [data, setData] =
    useState(null);

  useEffect(() => {

    const fetchData = async () => {

      const res =
        await api.get(
          "/fleet-risk"
        );

      setData(
        res.data
      );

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

  if (!data)
    return <h2>Loading...</h2>;

  return (
    <>
      <Header />

      <h1>
        🚨 Fleet Risk Radar
      </h1>

      <div
        style={{
          marginTop: "20px"
        }}
      >
        <h2>
          Active Alerts:
          {" "}
          {data.total_alerts}
        </h2>
      </div>

      <table
        style={{
          width: "100%",
          marginTop: "20px"
        }}
      >
        <thead>
          <tr>
            <th>Vehicle</th>
            <th>Dwell</th>
            <th>Risk</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>

          {data.alerts.map(
            (a, index) => (

              <tr key={index}>
                <td>
                  {a.vehicle}
                </td>

                <td>
                  {a.dwell}s
                </td>

                <td>
                  {a.risk}
                </td>

                <td>
                  {a.action}
                </td>
              </tr>

            )
          )}

        </tbody>

      </table>

    </>
  );

}

export default FleetRiskRadar;