import React from 'react';
import { FaChartLine, FaSearch, FaCalendarAlt, FaUsers } from 'react-icons/fa';
import './Dashboard.css';

// Mock data for dashboard
const trendingTopics = [
  { id: 1, topic: 'Acne patch routines', platform: 'YouTube', growth: '+45%' },
  { id: 2, topic: 'Glass skin tips', platform: 'Reddit', growth: '+32%' },
  { id: 3, topic: 'Sustainable packaging', platform: 'Twitter', growth: '+28%' },
  { id: 4, topic: 'Skincare minimalism', platform: 'Google Trends', growth: '+21%' }
];

const topPerformers = [
  { id: 1, title: '10 Days Glass Skin Challenge', format: 'Reels', engagement: '45K', platform: 'Instagram' },
  { id: 2, title: 'Nighttime Skincare Routine', format: 'YouTube Short', engagement: '32K', platform: 'YouTube' },
  { id: 3, title: 'Acne Treatment Myths', format: 'Thread', engagement: '28K', platform: 'Twitter' }
];

const Dashboard = () => {
  return (
    <div className="dashboard">
      <h1>Dashboard</h1>
      <p className="dashboard-subtitle">Welcome to your AI-powered content strategy platform</p>
      
      <div className="dashboard-stats">
        <div className="stat-card">
          <div className="stat-icon trend-icon">
            <FaChartLine />
          </div>
          <div className="stat-content">
            <h3>Trending Topics</h3>
            <p className="stat-value">24</p>
            <p className="stat-description">New trends discovered today</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon analyze-icon">
            <FaSearch />
          </div>
          <div className="stat-content">
            <h3>Content Analysis</h3>
            <p className="stat-value">156</p>
            <p className="stat-description">Posts analyzed this week</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon strategy-icon">
            <FaCalendarAlt />
          </div>
          <div className="stat-content">
            <h3>Content Calendar</h3>
            <p className="stat-value">18</p>
            <p className="stat-description">Scheduled posts this month</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon competitor-icon">
            <FaUsers />
          </div>
          <div className="stat-content">
            <h3>Competitor Tracking</h3>
            <p className="stat-value">5</p>
            <p className="stat-description">Competitors being monitored</p>
          </div>
        </div>
      </div>
      
      <div className="dashboard-grid">
        <div className="card full-width">
          <h2>Quick Actions</h2>
          <div className="quick-actions">
            <button className="action-btn">
              <FaChartLine className="action-icon" />
              <span>Discover Trends</span>
            </button>
            <button className="action-btn">
              <FaSearch className="action-icon" />
              <span>Analyze Content</span>
            </button>
            <button className="action-btn">
              <FaCalendarAlt className="action-icon" />
              <span>Generate Strategy</span>
            </button>
            <button className="action-btn">
              <FaUsers className="action-icon" />
              <span>Track Competitors</span>
            </button>
          </div>
        </div>
        
        <div className="card">
          <div className="card-header">
            <h2>Trending Topics</h2>
            <button className="btn-text">View All</button>
          </div>
          <div className="trending-topics">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Topic</th>
                  <th>Platform</th>
                  <th>Growth</th>
                </tr>
              </thead>
              <tbody>
                {trendingTopics.map(topic => (
                  <tr key={topic.id}>
                    <td>{topic.topic}</td>
                    <td>{topic.platform}</td>
                    <td className="text-success">{topic.growth}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
        
        <div className="card">
          <div className="card-header">
            <h2>Top Performing Content</h2>
            <button className="btn-text">View All</button>
          </div>
          <div className="top-performers">
            {topPerformers.map(content => (
              <div key={content.id} className="performer-card">
                <h3>{content.title}</h3>
                <div className="performer-details">
                  <span className="badge badge-primary">{content.format}</span>
                  <span className="badge badge-success">{content.platform}</span>
                  <span className="engagement">
                    <strong>{content.engagement}</strong> engagements
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
