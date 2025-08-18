import React, { useState } from 'react';
import { 
  FaPlus, 
  FaChartLine, 
  FaRegFileAlt, 
  FaRegTrashAlt, 
  FaRegEdit,
  FaTwitter,
  FaYoutube,
  FaInstagram,
  FaGlobe,
  FaLinkedin,
  FaSearch
} from 'react-icons/fa';
import './CompetitorTracker.css';

// Mock data for competitor tracking
const mockCompetitors = [
  {
    id: 1,
    name: 'GlowSkin',
    industry: 'Skincare',
    platforms: ['Instagram', 'YouTube', 'Website'],
    postFrequency: 'High (5-7 posts/week)',
    engagement: 'High',
    topContent: 'Tutorial videos, Before/After posts',
    strengths: ['Visual content', 'Influencer partnerships', 'User testimonials'],
    weaknesses: ['Limited educational content', 'Low blog activity'],
    handles: {
      instagram: '@glowskin',
      youtube: 'GlowSkin Official',
      website: 'glowskin.com'
    }
  },
  {
    id: 2,
    name: 'EcoBeauty',
    industry: 'Skincare',
    platforms: ['Instagram', 'Twitter', 'Website', 'LinkedIn'],
    postFrequency: 'Medium (3-4 posts/week)',
    engagement: 'Medium',
    topContent: 'Sustainability posts, Product launches',
    strengths: ['Brand storytelling', 'Eco-friendly messaging', 'Community engagement'],
    weaknesses: ['Inconsistent posting', 'Limited video content'],
    handles: {
      instagram: '@ecobeauty',
      twitter: '@ecobeauty',
      website: 'ecobeauty.com',
      linkedin: 'EcoBeauty'
    }
  },
  {
    id: 3,
    name: 'DermExpert',
    industry: 'Skincare',
    platforms: ['YouTube', 'Website', 'Instagram'],
    postFrequency: 'Medium (3-4 posts/week)',
    engagement: 'Very High',
    topContent: 'Expert advice videos, Ingredient breakdowns',
    strengths: ['Scientific authority', 'Educational content', 'Consistent branding'],
    weaknesses: ['Limited platform presence', 'Low community interaction'],
    handles: {
      youtube: 'DermExpert',
      website: 'dermexpert.com',
      instagram: '@dermexpert'
    }
  }
];

const mockContentPerformance = [
  {
    id: 1,
    competitor: 'GlowSkin',
    title: '10-Minute Glass Skin Routine',
    platform: 'Instagram',
    format: 'Reels',
    date: '2025-08-10',
    engagement: 45600,
    engagementRate: '8.2%',
    likes: 42300,
    comments: 3300,
    shares: 5200
  },
  {
    id: 2,
    competitor: 'GlowSkin',
    title: 'Summer Skincare Essentials',
    platform: 'YouTube',
    format: 'Long-form',
    date: '2025-08-05',
    engagement: 38200,
    engagementRate: '7.5%',
    likes: 35000,
    comments: 1200,
    shares: 2000
  },
  {
    id: 3,
    competitor: 'EcoBeauty',
    title: 'Sustainable Packaging Initiative',
    platform: 'LinkedIn',
    format: 'Article',
    date: '2025-08-12',
    engagement: 12500,
    engagementRate: '4.2%',
    likes: 10800,
    comments: 850,
    shares: 850
  },
  {
    id: 4,
    competitor: 'DermExpert',
    title: 'The Truth About Retinol',
    platform: 'YouTube',
    format: 'Long-form',
    date: '2025-08-08',
    engagement: 62400,
    engagementRate: '9.1%',
    likes: 58000,
    comments: 2400,
    shares: 2000
  }
];

const mockContentGaps = [
  {
    id: 1,
    topic: 'Skincare for Sensitive Skin',
    opportunity: 'High',
    competitorCoverage: 'Low',
    relatedKeywords: ['hypoallergenic', 'fragrance-free', 'dermatologist tested'],
    suggestedFormats: ['How-to Guide', 'Expert Interview', 'Product Comparison']
  },
  {
    id: 2,
    topic: 'Men\'s Skincare Routines',
    opportunity: 'Very High',
    competitorCoverage: 'Very Low',
    relatedKeywords: ['men skincare', 'grooming', 'beard care'],
    suggestedFormats: ['Quick Tutorial', 'Myth-busting', 'Beginner\'s Guide']
  },
  {
    id: 3,
    topic: 'Ingredient Deep Dives',
    opportunity: 'Medium',
    competitorCoverage: 'Medium',
    relatedKeywords: ['skincare ingredients', 'active ingredients', 'formulation'],
    suggestedFormats: ['Educational Series', 'Infographics', 'Expert Analysis']
  }
];

const CompetitorTracker = () => {
  const [activeTab, setActiveTab] = useState('overview');
  const [selectedCompetitor, setSelectedCompetitor] = useState(mockCompetitors[0]);
  const [searchQuery, setSearchQuery] = useState('');
  
  const handleCompetitorSelect = (competitor) => {
    setSelectedCompetitor(competitor);
  };
  
  const getPlatformIcon = (platform) => {
    switch(platform.toLowerCase()) {
      case 'instagram':
        return <FaInstagram className="platform-icon instagram" />;
      case 'youtube':
        return <FaYoutube className="platform-icon youtube" />;
      case 'twitter':
        return <FaTwitter className="platform-icon twitter" />;
      case 'linkedin':
        return <FaLinkedin className="platform-icon linkedin" />;
      case 'website':
        return <FaGlobe className="platform-icon website" />;
      default:
        return null;
    }
  };
  
  const filteredCompetitors = mockCompetitors.filter(competitor => 
    competitor.name.toLowerCase().includes(searchQuery.toLowerCase())
  );
  
  const filteredContent = mockContentPerformance.filter(content => 
    !selectedCompetitor || content.competitor === selectedCompetitor.name
  );

  return (
    <div className="competitor-tracker">
      <div className="page-header">
        <div>
          <h1>Competitor Tracker</h1>
          <p className="page-subtitle">Monitor and analyze your competitors' content strategy</p>
        </div>
        <button className="btn">
          <FaPlus className="btn-icon" />
          <span>Add Competitor</span>
        </button>
      </div>
      
      <div className="competitor-tabs">
        <button 
          className={`competitor-tab ${activeTab === 'overview' ? 'active' : ''}`}
          onClick={() => setActiveTab('overview')}
        >
          Overview
        </button>
        <button 
          className={`competitor-tab ${activeTab === 'content' ? 'active' : ''}`}
          onClick={() => setActiveTab('content')}
        >
          Content Performance
        </button>
        <button 
          className={`competitor-tab ${activeTab === 'gaps' ? 'active' : ''}`}
          onClick={() => setActiveTab('gaps')}
        >
          Content Gaps
        </button>
      </div>
      
      <div className="competitor-container">
        <div className="competitors-sidebar card">
          <div className="sidebar-header">
            <h3>Competitors</h3>
            <div className="search-box">
              <FaSearch className="search-icon" />
              <input 
                type="text" 
                placeholder="Search competitors..." 
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
              />
            </div>
          </div>
          
          <div className="competitors-list">
            {filteredCompetitors.map(competitor => (
              <div 
                key={competitor.id} 
                className={`competitor-item ${selectedCompetitor && selectedCompetitor.id === competitor.id ? 'selected' : ''}`}
                onClick={() => handleCompetitorSelect(competitor)}
              >
                <h4>{competitor.name}</h4>
                <div className="competitor-platforms">
                  {competitor.platforms.map((platform, index) => (
                    <span key={index} className="platform-badge">
                      {getPlatformIcon(platform)}
                    </span>
                  ))}
                </div>
                <div className="competitor-engagement">
                  <span className={`engagement-indicator ${competitor.engagement.toLowerCase().replace(' ', '-')}`}></span>
                  <span>{competitor.engagement} Engagement</span>
                </div>
              </div>
            ))}
          </div>
          
          <button className="btn btn-sm btn-full">
            <FaPlus className="btn-icon" />
            <span>Add New Competitor</span>
          </button>
        </div>
        
        <div className="competitor-content">
          {activeTab === 'overview' && selectedCompetitor && (
            <div className="competitor-overview">
              <div className="overview-header card">
                <div className="overview-title">
                  <h2>{selectedCompetitor.name}</h2>
                  <p>Industry: {selectedCompetitor.industry}</p>
                </div>
                <div className="overview-actions">
                  <button className="btn-icon">
                    <FaRegEdit />
                  </button>
                  <button className="btn-icon">
                    <FaRegTrashAlt />
                  </button>
                </div>
              </div>
              
              <div className="overview-details">
                <div className="overview-card card">
                  <h3>Platform Presence</h3>
                  <div className="platform-details">
                    {Object.entries(selectedCompetitor.handles).map(([platform, handle]) => (
                      <div key={platform} className="platform-item">
                        {getPlatformIcon(platform)}
                        <div className="platform-info">
                          <h4>{platform.charAt(0).toUpperCase() + platform.slice(1)}</h4>
                          <p>{handle}</p>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
                
                <div className="overview-card card">
                  <h3>Content Strategy</h3>
                  <div className="strategy-details">
                    <div className="strategy-item">
                      <h4>Post Frequency</h4>
                      <p>{selectedCompetitor.postFrequency}</p>
                    </div>
                    <div className="strategy-item">
                      <h4>Top Performing Content</h4>
                      <p>{selectedCompetitor.topContent}</p>
                    </div>
                  </div>
                </div>
                
                <div className="overview-card card">
                  <h3>SWOT Analysis</h3>
                  <div className="swot-container">
                    <div className="swot-section strengths">
                      <h4>Strengths</h4>
                      <ul>
                        {selectedCompetitor.strengths.map((strength, index) => (
                          <li key={index}>{strength}</li>
                        ))}
                      </ul>
                    </div>
                    <div className="swot-section weaknesses">
                      <h4>Weaknesses</h4>
                      <ul>
                        {selectedCompetitor.weaknesses.map((weakness, index) => (
                          <li key={index}>{weakness}</li>
                        ))}
                      </ul>
                    </div>
                  </div>
                </div>
                
                <div className="overview-card card">
                  <h3>Recommended Actions</h3>
                  <div className="actions-list">
                    <div className="action-item">
                      <div className="action-icon">
                        <FaChartLine />
                      </div>
                      <div className="action-content">
                        <h4>Analyze Top Content</h4>
                        <p>Study their most engaging content formats and topics</p>
                      </div>
                      <button className="btn-sm">View</button>
                    </div>
                    <div className="action-item">
                      <div className="action-icon">
                        <FaRegFileAlt />
                      </div>
                      <div className="action-content">
                        <h4>Identify Content Gaps</h4>
                        <p>Find topics they're not covering that you could target</p>
                      </div>
                      <button className="btn-sm">View</button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}
          
          {activeTab === 'content' && (
            <div className="content-performance">
              <div className="content-header card">
                <h2>Content Performance Analysis</h2>
                <div className="content-filters">
                  <div className="filter-group">
                    <label>Platform</label>
                    <select className="form-control form-control-sm">
                      <option value="">All Platforms</option>
                      <option value="instagram">Instagram</option>
                      <option value="youtube">YouTube</option>
                      <option value="twitter">Twitter</option>
                      <option value="linkedin">LinkedIn</option>
                    </select>
                  </div>
                  <div className="filter-group">
                    <label>Time Period</label>
                    <select className="form-control form-control-sm">
                      <option value="30">Last 30 Days</option>
                      <option value="90">Last 90 Days</option>
                      <option value="180">Last 6 Months</option>
                      <option value="365">Last Year</option>
                    </select>
                  </div>
                </div>
              </div>
              
              <div className="performance-table card">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Competitor</th>
                      <th>Content</th>
                      <th>Platform</th>
                      <th>Format</th>
                      <th>Date</th>
                      <th>Engagement</th>
                      <th>Eng. Rate</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredContent.map(content => (
                      <tr key={content.id}>
                        <td>{content.competitor}</td>
                        <td>{content.title}</td>
                        <td>
                          <div className="platform-cell">
                            {getPlatformIcon(content.platform)}
                            <span>{content.platform}</span>
                          </div>
                        </td>
                        <td>{content.format}</td>
                        <td>{content.date}</td>
                        <td>{content.engagement.toLocaleString()}</td>
                        <td>{content.engagementRate}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              
              <div className="engagement-breakdown card">
                <h3>Engagement Breakdown</h3>
                <p className="card-subtitle">Select a content piece from the table above to see detailed metrics</p>
                <div className="placeholder-chart">
                  <div className="chart-message">
                    <FaChartLine className="chart-icon" />
                    <p>Select content to view engagement metrics</p>
                  </div>
                </div>
              </div>
            </div>
          )}
          
          {activeTab === 'gaps' && (
            <div className="content-gaps">
              <div className="gaps-header card">
                <div>
                  <h2>Content Gap Analysis</h2>
                  <p className="card-subtitle">Identify topics your competitors aren't covering</p>
                </div>
                <button className="btn">
                  <FaPlus className="btn-icon" />
                  <span>Add to Strategy</span>
                </button>
              </div>
              
              <div className="gaps-grid">
                {mockContentGaps.map(gap => (
                  <div key={gap.id} className="gap-card card">
                    <div className="gap-header">
                      <h3>{gap.topic}</h3>
                      <div className={`opportunity-badge ${gap.opportunity.toLowerCase().replace(' ', '-')}`}>
                        {gap.opportunity} Opportunity
                      </div>
                    </div>
                    
                    <div className="gap-details">
                      <div className="gap-item">
                        <h4>Competitor Coverage</h4>
                        <p>{gap.competitorCoverage}</p>
                      </div>
                      
                      <div className="gap-item">
                        <h4>Related Keywords</h4>
                        <div className="keywords-list">
                          {gap.relatedKeywords.map((keyword, index) => (
                            <span key={index} className="keyword">{keyword}</span>
                          ))}
                        </div>
                      </div>
                      
                      <div className="gap-item">
                        <h4>Suggested Formats</h4>
                        <ul className="formats-list">
                          {gap.suggestedFormats.map((format, index) => (
                            <li key={index}>{format}</li>
                          ))}
                        </ul>
                      </div>
                    </div>
                    
                    <div className="gap-actions">
                      <button className="btn btn-sm">Add to Strategy</button>
                      <button className="btn-secondary btn-sm">Generate Content</button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default CompetitorTracker;
