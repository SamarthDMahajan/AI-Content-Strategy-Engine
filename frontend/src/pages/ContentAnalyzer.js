import React, { useState } from 'react';
import { FaChartBar, FaRegClock, FaRegCalendarAlt, FaRegCommentAlt, FaRegThumbsUp } from 'react-icons/fa';
import './ContentAnalyzer.css';

// Mock data for content analysis
const mockContentData = [
  {
    id: 1,
    title: '10 Days Glass Skin Challenge',
    platform: 'Instagram',
    format: 'Reels',
    engagement: 45000,
    impressions: 120000,
    publishDate: '2025-07-15',
    bestTime: '7:30 PM',
    hookStyle: 'Challenge',
    contentType: 'Tutorial',
    toneOfVoice: 'Enthusiastic',
    keyTriggers: ['Before/After', 'Quick Results', 'Step-by-Step'],
    performance: {
      engagement: 92,
      reach: 88,
      conversion: 76
    }
  },
  {
    id: 2,
    title: 'Nighttime Skincare Routine',
    platform: 'YouTube',
    format: 'Short',
    engagement: 32000,
    impressions: 95000,
    publishDate: '2025-07-10',
    bestTime: '8:45 PM',
    hookStyle: 'Question',
    contentType: 'How-to',
    toneOfVoice: 'Calm',
    keyTriggers: ['Relaxing', 'Self-care', 'Expert Tips'],
    performance: {
      engagement: 85,
      reach: 79,
      conversion: 68
    }
  },
  {
    id: 3,
    title: 'Acne Treatment Myths',
    platform: 'Twitter',
    format: 'Thread',
    engagement: 28000,
    impressions: 82000,
    publishDate: '2025-07-05',
    bestTime: '12:15 PM',
    hookStyle: 'Myth-busting',
    contentType: 'Educational',
    toneOfVoice: 'Authoritative',
    keyTriggers: ['Debunking', 'Expert Opinion', 'Surprising Facts'],
    performance: {
      engagement: 81,
      reach: 75,
      conversion: 62
    }
  },
  {
    id: 4,
    title: 'Sustainable Skincare Products Review',
    platform: 'YouTube',
    format: 'Long-form',
    engagement: 38000,
    impressions: 110000,
    publishDate: '2025-06-28',
    bestTime: '6:00 PM',
    hookStyle: 'Review',
    contentType: 'Product Review',
    toneOfVoice: 'Honest',
    keyTriggers: ['Eco-friendly', 'Honest Review', 'Comparison'],
    performance: {
      engagement: 87,
      reach: 82,
      conversion: 71
    }
  }
];

const ContentAnalyzer = () => {
  const [selectedContent, setSelectedContent] = useState(null);
  const [activeTab, setActiveTab] = useState('all');
  
  const handleContentClick = (content) => {
    setSelectedContent(content);
  };
  
  const filterContentByPlatform = (platform) => {
    if (platform === 'all') {
      return mockContentData;
    }
    return mockContentData.filter(content => content.platform.toLowerCase() === platform.toLowerCase());
  };
  
  const getPerformanceColor = (score) => {
    if (score >= 85) return '#28a745';
    if (score >= 70) return '#ffc107';
    return '#dc3545';
  };

  return (
    <div className="content-analyzer">
      <div className="page-header">
        <div>
          <h1>Content Analyzer</h1>
          <p className="page-subtitle">Analyze high-performing content across platforms</p>
        </div>
        <button className="btn">
          <span>Add New Content</span>
        </button>
      </div>
      
      <div className="platform-tabs">
        <button 
          className={`platform-tab ${activeTab === 'all' ? 'active' : ''}`}
          onClick={() => setActiveTab('all')}
        >
          All Platforms
        </button>
        <button 
          className={`platform-tab ${activeTab === 'instagram' ? 'active' : ''}`}
          onClick={() => setActiveTab('instagram')}
        >
          Instagram
        </button>
        <button 
          className={`platform-tab ${activeTab === 'youtube' ? 'active' : ''}`}
          onClick={() => setActiveTab('youtube')}
        >
          YouTube
        </button>
        <button 
          className={`platform-tab ${activeTab === 'twitter' ? 'active' : ''}`}
          onClick={() => setActiveTab('twitter')}
        >
          Twitter
        </button>
      </div>
      
      <div className="content-container">
        <div className="content-list">
          {filterContentByPlatform(activeTab).map(content => (
            <div 
              key={content.id} 
              className={`content-card ${selectedContent && selectedContent.id === content.id ? 'selected' : ''}`}
              onClick={() => handleContentClick(content)}
            >
              <div className="content-header">
                <h3>{content.title}</h3>
                <div className="content-badges">
                  <span className="badge badge-primary">{content.platform}</span>
                  <span className="badge badge-secondary">{content.format}</span>
                </div>
              </div>
              
              <div className="content-metrics">
                <div className="metric">
                  <FaRegThumbsUp className="metric-icon" />
                  <div className="metric-data">
                    <span className="metric-value">{content.engagement.toLocaleString()}</span>
                    <span className="metric-label">Engagement</span>
                  </div>
                </div>
                
                <div className="metric">
                  <FaRegCalendarAlt className="metric-icon" />
                  <div className="metric-data">
                    <span className="metric-value">{content.publishDate}</span>
                    <span className="metric-label">Published</span>
                  </div>
                </div>
              </div>
              
              <div className="content-type">
                <span>{content.contentType}</span>
                <span className="hook-style">Hook: {content.hookStyle}</span>
              </div>
            </div>
          ))}
        </div>
        
        {selectedContent && (
          <div className="content-analysis card">
            <h2>{selectedContent.title}</h2>
            <div className="analysis-header">
              <div className="platform-info">
                <span className="badge badge-primary">{selectedContent.platform}</span>
                <span className="badge badge-secondary">{selectedContent.format}</span>
              </div>
              <div className="publish-info">
                <FaRegCalendarAlt className="info-icon" />
                <span>Published: {selectedContent.publishDate}</span>
              </div>
            </div>
            
            <div className="performance-overview">
              <h3>Performance Overview</h3>
              <div className="performance-metrics">
                <div className="performance-metric">
                  <div className="metric-circle" style={{ 
                    background: `conic-gradient(${getPerformanceColor(selectedContent.performance.engagement)} ${selectedContent.performance.engagement}%, #e9ecef 0)` 
                  }}>
                    <span>{selectedContent.performance.engagement}%</span>
                  </div>
                  <h4>Engagement</h4>
                </div>
                
                <div className="performance-metric">
                  <div className="metric-circle" style={{ 
                    background: `conic-gradient(${getPerformanceColor(selectedContent.performance.reach)} ${selectedContent.performance.reach}%, #e9ecef 0)` 
                  }}>
                    <span>{selectedContent.performance.reach}%</span>
                  </div>
                  <h4>Reach</h4>
                </div>
                
                <div className="performance-metric">
                  <div className="metric-circle" style={{ 
                    background: `conic-gradient(${getPerformanceColor(selectedContent.performance.conversion)} ${selectedContent.performance.conversion}%, #e9ecef 0)` 
                  }}>
                    <span>{selectedContent.performance.conversion}%</span>
                  </div>
                  <h4>Conversion</h4>
                </div>
              </div>
            </div>
            
            <div className="content-details">
              <div className="detail-section">
                <h3>Content Breakdown</h3>
                <div className="detail-grid">
                  <div className="detail-item">
                    <h4>Content Type</h4>
                    <p>{selectedContent.contentType}</p>
                  </div>
                  <div className="detail-item">
                    <h4>Hook Style</h4>
                    <p>{selectedContent.hookStyle}</p>
                  </div>
                  <div className="detail-item">
                    <h4>Tone of Voice</h4>
                    <p>{selectedContent.toneOfVoice}</p>
                  </div>
                  <div className="detail-item">
                    <h4>Best Posting Time</h4>
                    <p>{selectedContent.bestTime}</p>
                  </div>
                </div>
              </div>
              
              <div className="detail-section">
                <h3>Key Engagement Triggers</h3>
                <div className="triggers-list">
                  {selectedContent.keyTriggers.map((trigger, index) => (
                    <div key={index} className="trigger-item">
                      <span className="trigger-bullet">•</span>
                      <span>{trigger}</span>
                    </div>
                  ))}
                </div>
              </div>
              
              <div className="detail-section">
                <h3>Audience Metrics</h3>
                <div className="metrics-summary">
                  <div className="summary-item">
                    <FaRegThumbsUp className="summary-icon" />
                    <div>
                      <h4>Total Engagement</h4>
                      <p>{selectedContent.engagement.toLocaleString()}</p>
                    </div>
                  </div>
                  <div className="summary-item">
                    <FaChartBar className="summary-icon" />
                    <div>
                      <h4>Impressions</h4>
                      <p>{selectedContent.impressions.toLocaleString()}</p>
                    </div>
                  </div>
                  <div className="summary-item">
                    <FaRegCommentAlt className="summary-icon" />
                    <div>
                      <h4>Engagement Rate</h4>
                      <p>{((selectedContent.engagement / selectedContent.impressions) * 100).toFixed(1)}%</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            
            <div className="analysis-actions">
              <button className="btn">Apply Insights to Strategy</button>
              <button className="btn-secondary">Generate Similar Content</button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ContentAnalyzer;
