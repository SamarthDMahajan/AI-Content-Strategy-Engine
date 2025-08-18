import React, { useState } from 'react';
import { 
  FaCalendarAlt, 
  FaChartLine, 
  FaRegLightbulb, 
  FaRegClock, 
  FaRegFileAlt,
  FaPlus,
  FaRegTrashAlt,
  FaRegEdit
} from 'react-icons/fa';
import './StrategyGenerator.css';

// Mock data for strategy generator
const mockGoals = [
  { id: 1, name: 'Increase Engagement' },
  { id: 2, name: 'Grow Audience' },
  { id: 3, name: 'Drive Conversions' },
  { id: 4, name: 'Build Brand Awareness' },
  { id: 5, name: 'Educate Audience' }
];

const mockTargetAudiences = [
  { id: 1, name: 'Gen Z' },
  { id: 2, name: 'Millennials' },
  { id: 3, name: 'Gen X' },
  { id: 4, name: 'Baby Boomers' },
  { id: 5, name: 'Professionals' },
  { id: 6, name: 'Students' }
];

const mockIndustries = [
  { id: 1, name: 'Skincare' },
  { id: 2, name: 'Fashion' },
  { id: 3, name: 'Technology' },
  { id: 4, name: 'Food & Beverage' },
  { id: 5, name: 'Health & Wellness' },
  { id: 6, name: 'Travel' }
];

const mockContentIdeas = [
  {
    id: 1,
    title: '5 Instagram-Proven Glass Skin Hacks',
    format: 'Blog Post + IG Reels',
    platform: 'Instagram, Website',
    estimatedEngagement: 'High',
    targetAudience: 'Gen Z, Millennials',
    keyPoints: [
      'Feature trending Korean skincare techniques',
      'Include before/after visuals',
      'Highlight affordable product alternatives',
      'End with a call-to-action for user submissions'
    ]
  },
  {
    id: 2,
    title: 'Acne Patch Routine: 7-Day Challenge',
    format: 'YouTube Shorts Series',
    platform: 'YouTube, TikTok',
    estimatedEngagement: 'Very High',
    targetAudience: 'Gen Z',
    keyPoints: [
      'Daily progress tracking format',
      'Feature user testimonials',
      'Include product application tips',
      'Create shareable results graphic for final day'
    ]
  },
  {
    id: 3,
    title: 'Sustainable Skincare: Myths vs. Facts',
    format: 'Twitter Thread + Infographic',
    platform: 'Twitter, LinkedIn',
    estimatedEngagement: 'Medium',
    targetAudience: 'Millennials, Gen X',
    keyPoints: [
      'Debunk common misconceptions',
      'Include verified statistics',
      'Feature expert quotes',
      'Provide actionable eco-friendly tips'
    ]
  }
];

const mockCalendarEvents = [
  {
    id: 1,
    title: '5 Instagram-Proven Glass Skin Hacks',
    date: '2025-08-25',
    platform: 'Instagram',
    format: 'Reels',
    status: 'Scheduled'
  },
  {
    id: 2,
    title: '5 Instagram-Proven Glass Skin Hacks',
    date: '2025-08-26',
    platform: 'Website',
    format: 'Blog Post',
    status: 'Draft'
  },
  {
    id: 3,
    title: 'Acne Patch Routine: Day 1',
    date: '2025-08-28',
    platform: 'YouTube',
    format: 'Short',
    status: 'Scheduled'
  },
  {
    id: 4,
    title: 'Acne Patch Routine: Day 2',
    date: '2025-08-29',
    platform: 'YouTube',
    format: 'Short',
    status: 'Planned'
  },
  {
    id: 5,
    title: 'Sustainable Skincare: Myths vs. Facts',
    date: '2025-09-01',
    platform: 'Twitter',
    format: 'Thread',
    status: 'Planned'
  },
  {
    id: 6,
    title: 'Sustainable Skincare: Myths vs. Facts',
    date: '2025-09-02',
    platform: 'LinkedIn',
    format: 'Infographic',
    status: 'Planned'
  }
];

const StrategyGenerator = () => {
  const [activeTab, setActiveTab] = useState('generator');
  const [selectedGoals, setSelectedGoals] = useState([1, 3]);
  const [selectedAudience, setSelectedAudience] = useState([1]);
  const [selectedIndustry, setSelectedIndustry] = useState(1);
  const [frequency, setFrequency] = useState(3);
  const [generatedStrategy, setGeneratedStrategy] = useState(true);
  
  const handleGoalToggle = (goalId) => {
    if (selectedGoals.includes(goalId)) {
      setSelectedGoals(selectedGoals.filter(id => id !== goalId));
    } else {
      setSelectedGoals([...selectedGoals, goalId]);
    }
  };
  
  const handleAudienceToggle = (audienceId) => {
    if (selectedAudience.includes(audienceId)) {
      setSelectedAudience(selectedAudience.filter(id => id !== audienceId));
    } else {
      setSelectedAudience([...selectedAudience, audienceId]);
    }
  };
  
  const handleIndustryChange = (e) => {
    setSelectedIndustry(parseInt(e.target.value));
  };
  
  const handleFrequencyChange = (e) => {
    setFrequency(parseInt(e.target.value));
  };
  
  const generateStrategy = () => {
    // In a real app, this would call an API to generate a strategy
    setGeneratedStrategy(true);
  };
  
  const getStatusClass = (status) => {
    switch(status.toLowerCase()) {
      case 'scheduled':
        return 'status-scheduled';
      case 'draft':
        return 'status-draft';
      case 'planned':
        return 'status-planned';
      default:
        return '';
    }
  };

  return (
    <div className="strategy-generator">
      <div className="page-header">
        <div>
          <h1>Strategy Generator</h1>
          <p className="page-subtitle">Create AI-powered content strategies</p>
        </div>
      </div>
      
      <div className="strategy-tabs">
        <button 
          className={`strategy-tab ${activeTab === 'generator' ? 'active' : ''}`}
          onClick={() => setActiveTab('generator')}
        >
          <FaRegLightbulb className="tab-icon" />
          <span>Strategy Generator</span>
        </button>
        <button 
          className={`strategy-tab ${activeTab === 'calendar' ? 'active' : ''}`}
          onClick={() => setActiveTab('calendar')}
        >
          <FaCalendarAlt className="tab-icon" />
          <span>Content Calendar</span>
        </button>
      </div>
      
      {activeTab === 'generator' && (
        <div className="generator-container">
          <div className="generator-form card">
            <h2>Define Your Strategy</h2>
            <div className="form-section">
              <h3>1. Select Your Goals</h3>
              <div className="goals-grid">
                {mockGoals.map(goal => (
                  <div 
                    key={goal.id}
                    className={`goal-item ${selectedGoals.includes(goal.id) ? 'selected' : ''}`}
                    onClick={() => handleGoalToggle(goal.id)}
                  >
                    {goal.name}
                  </div>
                ))}
              </div>
            </div>
            
            <div className="form-section">
              <h3>2. Target Audience</h3>
              <div className="audience-grid">
                {mockTargetAudiences.map(audience => (
                  <div 
                    key={audience.id}
                    className={`audience-item ${selectedAudience.includes(audience.id) ? 'selected' : ''}`}
                    onClick={() => handleAudienceToggle(audience.id)}
                  >
                    {audience.name}
                  </div>
                ))}
              </div>
            </div>
            
            <div className="form-section">
              <h3>3. Industry & Content Details</h3>
              <div className="form-row">
                <div className="form-group">
                  <label>Industry</label>
                  <select 
                    className="form-control" 
                    value={selectedIndustry}
                    onChange={handleIndustryChange}
                  >
                    {mockIndustries.map(industry => (
                      <option key={industry.id} value={industry.id}>
                        {industry.name}
                      </option>
                    ))}
                  </select>
                </div>
                
                <div className="form-group">
                  <label>Post Frequency (per week)</label>
                  <select 
                    className="form-control"
                    value={frequency}
                    onChange={handleFrequencyChange}
                  >
                    <option value="1">1 post per week</option>
                    <option value="2">2 posts per week</option>
                    <option value="3">3 posts per week</option>
                    <option value="5">5 posts per week</option>
                    <option value="7">7 posts per week</option>
                  </select>
                </div>
              </div>
              
              <div className="form-group">
                <label>Additional Requirements (Optional)</label>
                <textarea 
                  className="form-control" 
                  placeholder="E.g., specific topics to cover, content tone, campaign focus..."
                  rows="3"
                ></textarea>
              </div>
            </div>
            
            <div className="form-actions">
              <button className="btn" onClick={generateStrategy}>
                Generate Strategy
              </button>
              <button className="btn-secondary">
                Save as Template
              </button>
            </div>
          </div>
          
          {generatedStrategy && (
            <div className="generated-strategy">
              <div className="strategy-header card">
                <div className="strategy-title">
                  <h2>Your Content Strategy</h2>
                  <p>Generated for {mockIndustries.find(i => i.id === selectedIndustry)?.name} industry targeting {selectedAudience.map(id => mockTargetAudiences.find(a => a.id === id)?.name).join(', ')}</p>
                </div>
                <div className="strategy-actions">
                  <button className="btn">
                    <FaCalendarAlt className="btn-icon" />
                    <span>Add to Calendar</span>
                  </button>
                  <button className="btn-secondary">
                    <FaRegFileAlt className="btn-icon" />
                    <span>Export as PDF</span>
                  </button>
                </div>
              </div>
              
              <div className="content-ideas card">
                <div className="card-header">
                  <h3>Content Ideas</h3>
                  <button className="btn-text">
                    <FaPlus className="icon-small" />
                    <span>Add Custom Idea</span>
                  </button>
                </div>
                
                <div className="ideas-list">
                  {mockContentIdeas.map(idea => (
                    <div key={idea.id} className="idea-card">
                      <div className="idea-header">
                        <h4>{idea.title}</h4>
                        <div className="idea-actions">
                          <button className="action-btn">
                            <FaRegEdit />
                          </button>
                          <button className="action-btn">
                            <FaRegTrashAlt />
                          </button>
                        </div>
                      </div>
                      
                      <div className="idea-details">
                        <div className="detail">
                          <span className="detail-label">Format:</span>
                          <span className="detail-value">{idea.format}</span>
                        </div>
                        <div className="detail">
                          <span className="detail-label">Platform:</span>
                          <span className="detail-value">{idea.platform}</span>
                        </div>
                        <div className="detail">
                          <span className="detail-label">Est. Engagement:</span>
                          <span className="detail-value">{idea.estimatedEngagement}</span>
                        </div>
                        <div className="detail">
                          <span className="detail-label">Target Audience:</span>
                          <span className="detail-value">{idea.targetAudience}</span>
                        </div>
                      </div>
                      
                      <div className="idea-key-points">
                        <h5>Key Points</h5>
                        <ul>
                          {idea.keyPoints.map((point, index) => (
                            <li key={index}>{point}</li>
                          ))}
                        </ul>
                      </div>
                      
                      <button className="btn btn-sm">Add to Calendar</button>
                    </div>
                  ))}
                </div>
              </div>
              
              <div className="strategy-insights card">
                <h3>Strategy Insights</h3>
                <div className="insights-grid">
                  <div className="insight-card">
                    <div className="insight-icon">
                      <FaRegClock />
                    </div>
                    <div className="insight-content">
                      <h4>Best Posting Times</h4>
                      <p>Instagram: 7-9 PM IST</p>
                      <p>YouTube: 6-8 PM IST</p>
                      <p>Twitter: 12-2 PM IST</p>
                    </div>
                  </div>
                  
                  <div className="insight-card">
                    <div className="insight-icon">
                      <FaChartLine />
                    </div>
                    <div className="insight-content">
                      <h4>Recommended Content Mix</h4>
                      <p>40% Educational</p>
                      <p>30% Inspirational</p>
                      <p>20% Promotional</p>
                      <p>10% User-generated</p>
                    </div>
                  </div>
                  
                  <div className="insight-card">
                    <div className="insight-icon">
                      <FaRegLightbulb />
                    </div>
                    <div className="insight-content">
                      <h4>Engagement Boosters</h4>
                      <p>Challenge-based content</p>
                      <p>Before/After comparisons</p>
                      <p>Expert tips & tutorials</p>
                      <p>User testimonials</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>
      )}
      
      {activeTab === 'calendar' && (
        <div className="calendar-container">
          <div className="calendar-header card">
            <div className="calendar-title">
              <h2>Content Calendar</h2>
              <p>August - September 2025</p>
            </div>
            <div className="calendar-actions">
              <button className="btn">
                <FaPlus className="btn-icon" />
                <span>Add Content</span>
              </button>
              <button className="btn-secondary">
                <FaRegFileAlt className="btn-icon" />
                <span>Export Calendar</span>
              </button>
            </div>
          </div>
          
          <div className="calendar-view card">
            <div className="calendar-filters">
              <div className="filter-group">
                <label>Platform</label>
                <select className="form-control form-control-sm">
                  <option value="">All Platforms</option>
                  <option value="instagram">Instagram</option>
                  <option value="youtube">YouTube</option>
                  <option value="twitter">Twitter</option>
                  <option value="linkedin">LinkedIn</option>
                  <option value="website">Website</option>
                </select>
              </div>
              
              <div className="filter-group">
                <label>Status</label>
                <select className="form-control form-control-sm">
                  <option value="">All Statuses</option>
                  <option value="scheduled">Scheduled</option>
                  <option value="draft">Draft</option>
                  <option value="planned">Planned</option>
                </select>
              </div>
              
              <div className="filter-group">
                <label>Format</label>
                <select className="form-control form-control-sm">
                  <option value="">All Formats</option>
                  <option value="reels">Reels</option>
                  <option value="short">Short</option>
                  <option value="thread">Thread</option>
                  <option value="blog">Blog Post</option>
                  <option value="infographic">Infographic</option>
                </select>
              </div>
            </div>
            
            <table className="calendar-table">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Content</th>
                  <th>Platform</th>
                  <th>Format</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {mockCalendarEvents.map(event => (
                  <tr key={event.id}>
                    <td>{event.date}</td>
                    <td>{event.title}</td>
                    <td>{event.platform}</td>
                    <td>{event.format}</td>
                    <td>
                      <span className={`status-badge ${getStatusClass(event.status)}`}>
                        {event.status}
                      </span>
                    </td>
                    <td>
                      <div className="table-actions">
                        <button className="action-btn">
                          <FaRegEdit />
                        </button>
                        <button className="action-btn">
                          <FaRegTrashAlt />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};

export default StrategyGenerator;
