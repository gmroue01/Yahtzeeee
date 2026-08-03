import { NavLink, Route, Routes } from "react-router-dom";
import PlayPage from "./pages/PlayPage";
import ModelWatchPage from "./pages/ModelWatchPage";
import "./App.css";

export default function App() {
  return (
    <div className="app-shell">
      <header className="app-header">
        <div className="app-header__brand">🎲 Yahtzee</div>
        <nav className="app-header__nav">
          <NavLink to="/" end className={({ isActive }) => (isActive ? "is-active" : "")}>
            Jouer
          </NavLink>
          <NavLink to="/modele" className={({ isActive }) => (isActive ? "is-active" : "")}>
            Modèle
          </NavLink>
        </nav>
      </header>

      <main className="app-main">
        <Routes>
          <Route path="/" element={<PlayPage />} />
          <Route path="/modele" element={<ModelWatchPage />} />
        </Routes>
      </main>
    </div>
  );
}
