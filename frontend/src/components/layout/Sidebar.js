import React from 'react';
import { NavLink } from 'react-router-dom';
import { 
  FaHome, 
  FaChartLine, 
  FaSearch, 
  FaCalendarAlt, 
  FaUsers 
} from 'react-icons/fa';
import './Sidebar.css';

const Sidebar = () => {
  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <h2>ContentAI</h2>
        <p>Strategy Platform</p>
      </div>
      
      <nav className="sidebar-nav">
        <ul>
          <li>
            <NavLink to="/" className={({ isActive }) => isActive ? 'active' : ''}>
              <FaHome className="icon" />
              <span>Dashboard</span>
            </NavLink>
          </li>
          <li>
            <NavLink to="/trends" className={({ isActive }) => isActive ? 'active' : ''}>
              <FaChartLine className="icon" />
              <span>Trend Discovery</span>
            </NavLink>
          </li>
          <li>
            <NavLink to="/analyzer" className={({ isActive }) => isActive ? 'active' : ''}>
              <FaSearch className="icon" />
              <span>Content Analyzer</span>
            </NavLink>
          </li>
          <li>
            <NavLink to="/strategy" className={({ isActive }) => isActive ? 'active' : ''}>
              <FaCalendarAlt className="icon" />
              <span>Strategy Generator</span>
            </NavLink>
          </li>
          <li>
            <NavLink to="/competitors" className={({ isActive }) => isActive ? 'active' : ''}>
              <FaUsers className="icon" />
              <span>Competitor Tracker</span>
            </NavLink>
          </li>
        </ul>
      </nav>
      
      <div className="sidebar-footer">
        <p>© 2025 ContentAI</p>
      </div>
    </div>
  );
};

export default Sidebar;
