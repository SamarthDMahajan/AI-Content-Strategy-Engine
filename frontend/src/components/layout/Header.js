import React, { useState } from 'react';
import { FaBell, FaUser, FaSearch, FaCog } from 'react-icons/fa';
import './Header.css';

const Header = () => {
  const [searchQuery, setSearchQuery] = useState('');
  
  const handleSearch = (e) => {
    e.preventDefault();
    // Search functionality would be implemented here
    console.log('Searching for:', searchQuery);
  };

  return (
    <header className="header">
      <div className="header-search">
        <form onSubmit={handleSearch}>
          <div className="search-input">
            <FaSearch className="search-icon" />
            <input
              type="text"
              placeholder="Search trends, content, competitors..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </form>
      </div>
      
      <div className="header-right">
        <div className="header-actions">
          <button className="btn-icon">
            <FaBell />
            <span className="notification-badge">3</span>
          </button>
          
          <button className="btn-icon">
            <FaCog />
          </button>
        </div>
        
        <div className="user-profile">
          <div className="user-info">
            <span className="user-name">John Doe</span>
            <span className="user-role">Content Strategist</span>
          </div>
          <div className="user-avatar">
            <FaUser />
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
