import { BrowserRouter, Routes, Route } from "react-router-dom";

import Sidebar from "./components/Sidebar";

import FleetOpsSummary from "./pages/FleetOpsSummary";
import YardDigitalTwin from "./pages/YardDigitalTwin";
import VehicleDetection from "./pages/VehicleDetection";
import CongestionEngine from "./pages/CongestionEngine";
import AIYardManager from "./pages/AIYardManager";
import DriversHandlers from "./pages/DriversHandlers";
import SustainabilityLedger from "./pages/SustainabilityLedger";
import SystemHealth from "./pages/SystemHealth";
import BusinessImpact from "./pages/BusinessImpact";
import DecisionSimulator from "./pages/DecisionSimulator";
import BayOptimizer from "./pages/BayOptimizer";
import OptimizationCenter from "./pages/OptimizationCenter";
import FleetRiskRadar from "./pages/FleetRiskRadar";


function App() {
  return (
    <BrowserRouter>
      <div
        style={{
          display: "flex",
          minHeight: "100vh",
          background: "#050b14",
          color: "white",
        }}
      >
        <Sidebar />

        <div
          style={{
            flex: 1,
            padding: "24px",
          }}
        >
          <Routes>
            <Route
              path="/"
              element={<FleetOpsSummary />}
            />

            <Route
              path="/digital-twin"
              element={<YardDigitalTwin />}
            />

            <Route
              path="/vehicle-detection"
              element={<VehicleDetection />}
            />

            <Route
              path="/congestion"
              element={<CongestionEngine />}
            />

            <Route
              path="/yard-manager"
              element={<AIYardManager />}
            />

            <Route
              path="/bay-optimizer"
              element={<BayOptimizer />}
            />

            <Route
             path="/optimization-center"
             element={<OptimizationCenter />}
            />

            <Route
             path="/fleet-risk"
             element={<FleetRiskRadar />}
            />

            <Route
              path="/drivers"
              element={<DriversHandlers />}
            />

            <Route
              path="/sustainability"
              element={<SustainabilityLedger />}
            />

            <Route
              path="/business-impact"
              element={<BusinessImpact />}
            />

            <Route
            path="/decision-simulator"
            element={<DecisionSimulator />}
            />

            <Route
              path="/health"
              element={<SystemHealth />}
            />
          </Routes>
        </div>
      </div>
    </BrowserRouter>
  );
}

export default App;