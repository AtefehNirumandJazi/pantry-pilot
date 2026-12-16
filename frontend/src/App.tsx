import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import { TableProvider } from "./contexts/TableContext";
import { extensionRoutes } from "./extensions.runtime";
import Dashboard from "./pages/Dashboard";
import Pantry from "./pages/Pantry";
import Ingredients from "./pages/Ingredients";
import Recipes from "./pages/Recipes";
import MealPlan from "./pages/MealPlan";
import ShoppingList from "./pages/ShoppingList";

function App() {
  return (
    <TableProvider>
      <div className="app-container">
        <main className="app-main">
          <Routes>
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/pantry" element={<Pantry />} />
            <Route path="/ingredients" element={<Ingredients />} />
            <Route path="/recipes" element={<Recipes />} />
            <Route path="/meal-plan" element={<MealPlan />} />
            <Route path="/shopping-list" element={<ShoppingList />} />
            {extensionRoutes()}
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
            <Route path="*" element={<Navigate to="/dashboard" replace />} />
          </Routes>
        </main>
        <footer style={{ padding: "12px 16px", textAlign: "center", fontSize: "12px", opacity: 0.7 }}>
          <a href="https://github.com/BESSER-PEARL/BESSER" target="_blank" rel="noopener noreferrer" style={{ color: "inherit" }}>
            Built with BESSER
          </a>
        </footer>
      </div>
    </TableProvider>
  );
}
export default App;
