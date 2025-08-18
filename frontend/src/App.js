import React from 'react';
import { Routes, Route } from 'react-router-dom';
import './App.css';

// Layout Components
import Sidebar from './components/layout/Sidebar';
import Header from './components/layout/Header';

// Pages
import Dashboard from './pages/Dashboard';
import TrendDiscovery from './pages/TrendDiscovery';
import ContentAnalyzer from './pages/ContentAnalyzer';
import StrategyGenerator from './pages/StrategyGenerator';
import CompetitorTracker from './pages/CompetitorTracker';

function App() {
  return (
    <div className="app">
      <Sidebar />
      <div className="main-content">
        <Header />
        <div className="page-container">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/trends" element={<TrendDiscovery />} />
            <Route path="/analyzer" element={<ContentAnalyzer />} />
            <Route path="/strategy" element={<StrategyGenerator />} />
            <Route path="/competitors" element={<CompetitorTracker />} />
          </Routes>
        </div>
      </div>
    </div>
  );
}

export default App;
