import React, { useState } from 'react';
import { FaTwitter, FaYoutube, FaReddit, FaGoogle, FaFilter } from 'react-icons/fa';
import './TrendDiscovery.css';

// Mock data for trending topics
const mockTrends = [
  { 
    id: 1, 
    topic: 'Acne patch routines', 
    platform: 'YouTube', 
    growth: '+45%', 
    sentiment: 'Positive',
    volume: 'High',
    category: 'Skincare',
    relatedKeywords: ['pimple patches', 'overnight acne treatment', 'hydrocolloid patches']
  },
  { 
    id: 2, 
    topic: 'Glass skin tips', 
    platform: 'Reddit', 
    growth: '+32%', 
    sentiment: 'Positive',
    volume: 'Medium',
    category: 'Skincare',
    relatedKeywords: ['korean skincare', 'dewy skin', 'skin hydration']
  },
  { 
    id: 3, 
    topic: 'Sustainable packaging', 
    platform: 'Twitter', 
    growth: '+28%', 
    sentiment: 'Positive',
    volume: 'Medium',
    category: 'Sustainability',
    relatedKeywords: ['eco-friendly', 'plastic-free', 'biodegradable']
  },
  { 
    id: 4, 
    topic: 'Skincare minimalism', 
    platform: 'Google Trends', 
    growth: '+21%', 
    sentiment: 'Neutral',
    volume: 'Low',
    category: 'Skincare',
    relatedKeywords: ['simple routine', 'essential products', 'less is more']
  },
  { 
    id: 5, 
    topic: 'UGC skincare reviews', 
    platform: 'YouTube', 
    growth: '+38%', 
    sentiment: 'Mixed',
    volume: 'High',
    category: 'Reviews',
    relatedKeywords: ['honest reviews', 'user generated content', 'before and after']
  },
  { 
    id: 6, 
    topic: 'Skin barrier repair', 
    platform: 'Reddit', 
    growth: '+41%', 
    sentiment: 'Positive',
    volume: 'High',
    category: 'Skincare',
    relatedKeywords: ['damaged skin', 'ceramides', 'gentle skincare']
  }
];

const TrendDiscovery = () => {
  const [activeTab, setActiveTab] = useState('all');
  const [showFilters, setShowFilters] = useState(false);
  const [selectedTrend, setSelectedTrend] = useState(null);
  
  const filterTrendsByPlatform = (platform) => {
    if (platform === 'all') {
      return mockTrends;
    }
    return mockTrends.filter(trend => trend.platform.toLowerCase() === platform);
  };
  
  const handleTrendClick = (trend) => {
    setSelectedTrend(trend);
  };
  
  const getPlatformIcon = (platform) => {
    switch(platform.toLowerCase()) {
      case 'twitter':
        return <FaTwitter className="platform-icon twitter" />;
      case 'youtube':
        return <FaYoutube className="platform-icon youtube" />;
      case 'reddit':
        return <FaReddit className="platform-icon reddit" />;
      case 'google trends':
        return <FaGoogle className="platform-icon google" />;
      default:
        return null;
    }
  };
  
  const getSentimentClass = (sentiment) => {
    switch(sentiment.toLowerCase()) {
      case 'positive':
        return 'badge-success';
      case 'negative':
        return 'badge-danger';
      case 'mixed':
        return 'badge-warning';
      default:
        return 'badge-primary';
    }
  };

  return (
    <div className="trend-discovery">
      <div className="page-header">
        <div>
          <h1>Trend Discovery</h1>
          <p className="page-subtitle">Discover trending topics across platforms</p>
        </div>
        <button className="btn" onClick={() => setShowFilters(!showFilters)}>
          <FaFilter className="btn-icon" />
          <span>Filters</span>
        </button>
      </div>
      
      {showFilters && (
        <div className="filters-panel card">
          <div className="filter-group">
            <label>Category</label>
            <select className="form-control">
              <option value="">All Categories</option>
              <option value="skincare">Skincare</option>
              <option value="sustainability">Sustainability</option>
              <option value="reviews">Reviews</option>
            </select>
          </div>
          
          <div className="filter-group">
            <label>Sentiment</label>
            <select className="form-control">
              <option value="">All Sentiments</option>
              <option value="positive">Positive</option>
              <option value="negative">Negative</option>
              <option value="neutral">Neutral</option>
              <option value="mixed">Mixed</option>
            </select>
          </div>
          
          <div className="filter-group">
            <label>Volume</label>
            <select className="form-control">
              <option value="">All Volumes</option>
              <option value="high">High</option>
              <option value="medium">Medium</option>
              <option value="low">Low</option>
            </select>
          </div>
          
          <div className="filter-group">
            <label>Growth</label>
            <select className="form-control">
              <option value="">All Growth Rates</option>
              <option value="high">High (30%+)</option>
              <option value="medium">Medium (15-30%)</option>
              <option value="low">Low (0-15%)</option>
            </select>
          </div>
          
          <div className="filter-actions">
            <button className="btn">Apply Filters</button>
            <button className="btn-secondary">Reset</button>
          </div>
        </div>
      )}
      
      <div className="platform-tabs">
        <button 
          className={`platform-tab ${activeTab === 'all' ? 'active' : ''}`}
          onClick={() => setActiveTab('all')}
        >
          All Platforms
        </button>
        <button 
          className={`platform-tab ${activeTab === 'twitter' ? 'active' : ''}`}
          onClick={() => setActiveTab('twitter')}
        >
          <FaTwitter /> Twitter
        </button>
        <button 
          className={`platform-tab ${activeTab === 'youtube' ? 'active' : ''}`}
          onClick={() => setActiveTab('youtube')}
        >
          <FaYoutube /> YouTube
        </button>
        <button 
          className={`platform-tab ${activeTab === 'reddit' ? 'active' : ''}`}
          onClick={() => setActiveTab('reddit')}
        >
          <FaReddit /> Reddit
        </button>
        <button 
          className={`platform-tab ${activeTab === 'google trends' ? 'active' : ''}`}
          onClick={() => setActiveTab('google trends')}
        >
          <FaGoogle /> Google Trends
        </button>
      </div>
      
      <div className="trends-container">
        <div className="trends-list">
          {filterTrendsByPlatform(activeTab).map(trend => (
            <div 
              key={trend.id} 
              className={`trend-card ${selectedTrend && selectedTrend.id === trend.id ? 'selected' : ''}`}
              onClick={() => handleTrendClick(trend)}
            >
              <div className="trend-header">
                <h3>{trend.topic}</h3>
                {getPlatformIcon(trend.platform)}
              </div>
              <div className="trend-stats">
                <span className="growth text-success">{trend.growth}</span>
                <span className={`badge ${getSentimentClass(trend.sentiment)}`}>{trend.sentiment}</span>
                <span className="badge badge-primary">{trend.volume} Volume</span>
              </div>
              <div className="trend-category">
                <span>Category: {trend.category}</span>
              </div>
            </div>
          ))}
        </div>
        
        {selectedTrend && (
          <div className="trend-details card">
            <h2>{selectedTrend.topic}</h2>
            <div className="trend-detail-header">
              {getPlatformIcon(selectedTrend.platform)}
              <span className="platform-name">{selectedTrend.platform}</span>
              <span className="growth text-success">{selectedTrend.growth}</span>
            </div>
            
            <div className="trend-metrics">
              <div className="metric">
                <h4>Sentiment</h4>
                <span className={`badge ${getSentimentClass(selectedTrend.sentiment)}`}>{selectedTrend.sentiment}</span>
              </div>
              <div className="metric">
                <h4>Volume</h4>
                <span className="badge badge-primary">{selectedTrend.volume}</span>
              </div>
              <div className="metric">
                <h4>Category</h4>
                <span>{selectedTrend.category}</span>
              </div>
            </div>
            
            <div className="related-keywords">
              <h4>Related Keywords</h4>
              <div className="keywords-list">
                {selectedTrend.relatedKeywords.map((keyword, index) => (
                  <span key={index} className="keyword">{keyword}</span>
                ))}
              </div>
            </div>
            
            <div className="trend-actions">
              <button className="btn">Add to Strategy</button>
              <button className="btn-secondary">Generate Content Ideas</button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default TrendDiscovery;
