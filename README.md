# ContentAI - AI-Powered Content Strategy Platform

ContentAI is a comprehensive platform that helps content teams discover trends, analyze high-performing content, track competitors, and generate full content strategies — all from one unified dashboard.

## Features

- **Trend Discovery**: Source real-time trends across platforms like Twitter, YouTube, Reddit, and Google Trends
- **Content Analyzer**: Deconstruct top-performing content — tone, type, timing, engagement triggers
- **Strategy Generator**: Generate titles, formats, post timings, and auto-build a 30-day calendar aligned to user goals
- **Competitor Tracker**: Track competitors' handles across platforms — post frequency, formats, topic focus, and performance metrics

## Tech Stack

- **Frontend**: React.js
- **Backend**: Python + FastAPI
- **APIs**: Twitter, YouTube, Reddit, Google Trends (mocked in this version)
- **AI & NLP**: OpenAI GPT, custom models for tone/format detection
- **Data Store**: MongoDB (mocked in this version)
- **Visualizations**: D3.js, Chart.js

## Project Structure

```
content-strategy-ai/
├── frontend/                # React frontend
│   ├── public/              # Public assets
│   └── src/                 # Source files
│       ├── components/      # Reusable components
│       │   └── layout/      # Layout components
│       └── pages/           # Page components
├── backend/                 # FastAPI backend
│   ├── app/                 # Application code
│   │   ├── routers/         # API routes
│   │   └── models/          # Data models
│   └── requirements.txt     # Python dependencies
```

## Getting Started

### Prerequisites

- Node.js (v14+)
- Python (v3.8+)
- npm or yarn

### Quick Start (Recommended)

We provide convenient setup scripts that automate the installation and startup process:

#### Windows Users

1. Run the setup script:
   ```
   content-strategy-ai\setup-and-run.bat
   ```

2. Follow the on-screen prompts to set up and run the application.

#### macOS/Linux Users

1. Make the script executable:
   ```
   chmod +x content-strategy-ai/setup-and-run.sh
   ```

2. Run the setup script:
   ```
   ./content-strategy-ai/setup-and-run.sh
   ```

3. Follow the on-screen prompts to set up and run the application.

### Manual Setup

If you prefer to set up the application manually, follow these steps:

#### Frontend Setup

1. Navigate to the frontend directory:
   ```
   cd content-strategy-ai/frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm start
   ```

4. The frontend will be available at `http://localhost:3000`

#### Backend Setup

1. Navigate to the backend directory:
   ```
   cd content-strategy-ai/backend
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the FastAPI server:
   ```
   python run.py
   ```

5. The API will be available at `http://localhost:8000`
6. API documentation will be available at `http://localhost:8000/docs`

### Troubleshooting

#### Common Issues

1. **Port Already in Use**
   - If port 3000 is already in use, React will typically offer to use a different port automatically.
   - If port 8000 is already in use, you can modify the port in `backend/run.py`.

2. **Node.js or npm Issues**
   - Ensure you have Node.js v14 or higher installed: `node --version`
   - Try clearing npm cache: `npm cache clean --force`
   - If you encounter EACCES errors, you may need to fix npm permissions.

3. **Python or pip Issues**
   - Ensure you have Python 3.8 or higher installed: `python --version` or `python3 --version`
   - If pip install fails, try upgrading pip: `pip install --upgrade pip`
   - On Windows, ensure Python is added to your PATH environment variable.

4. **Backend Not Connecting**
   - Check if the backend server is running
   - Verify CORS settings in `backend/app/main.py` if you're experiencing cross-origin issues
   - Check the console for any error messages

5. **Frontend Not Loading**
   - Clear your browser cache
   - Check browser console for JavaScript errors
   - Verify that all dependencies were installed correctly

### Testing the Application

We provide demo test scripts to help you verify that the application is running correctly:

#### Windows Users

1. Run the test script:
   ```
   content-strategy-ai\test-demo.bat
   ```

2. The script will check if both frontend and backend servers are running, open the application in your browser, and provide test instructions.

#### macOS/Linux Users

1. Make the script executable:
   ```
   chmod +x content-strategy-ai/test-demo.sh
   ```

2. Run the test script:
   ```
   ./content-strategy-ai/test-demo.sh
   ```

3. The script will check if both frontend and backend servers are running, open the application in your browser, and provide test instructions.

#### Sample Interactions

Once the application is running, try these sample interactions:

1. **Trend Discovery**: View trending topics across different platforms
2. **Content Analyzer**: See analysis of high-performing content
3. **Strategy Generator**: Enter "skincare content for Gen Z" and click "Generate Strategy"
4. **Competitor Tracker**: View competitor analysis and content gaps

You can also test the backend API directly by visiting `http://localhost:8000/docs` to access the Swagger UI documentation.

## API Endpoints

### Authentication

- `POST /api/auth/token` - Get access token
- `POST /api/auth/register` - Register a new user
- `GET /api/auth/users/me` - Get current user info

### Trend Discovery

- `GET /api/trends` - Get trending topics
- `GET /api/trends/{trend_id}` - Get specific trend
- `GET /api/trends/analyze/{trend_id}` - Get trend analysis

### Content Analysis

- `GET /api/content` - Get analyzed content
- `GET /api/content/{content_id}` - Get specific content
- `GET /api/content/performance/{content_id}` - Get content performance
- `POST /api/content/analyze` - Analyze content from URL

### Strategy Generator

- `GET /api/strategy` - Get content strategies
- `GET /api/strategy/{strategy_id}` - Get specific strategy
- `POST /api/strategy/generate` - Generate a content strategy
- `POST /api/strategy/{strategy_id}/calendar` - Generate a content calendar

### Competitor Tracking

- `GET /api/competitors` - Get competitors
- `GET /api/competitors/{competitor_id}` - Get specific competitor
- `GET /api/competitors/{competitor_id}/content` - Get competitor content
- `GET /api/competitors/content/top` - Get top performing content
- `GET /api/competitors/gaps` - Get content gap opportunities

## Future Enhancements

- Real API integrations with social media platforms
- Advanced AI-powered content analysis
- User authentication and multi-user support
- Custom dashboards and reporting
- Mobile application

## License

This project is licensed under the MIT License - see the LICENSE file for details.
