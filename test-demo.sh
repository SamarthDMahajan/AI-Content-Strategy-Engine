#!/bin/bash

echo "==================================================="
echo "ContentAI - Demo Test Script"
echo "==================================================="
echo ""
echo "This script will check if the application is running and open it in your browser."
echo ""

# Check if frontend is running
echo "Checking if frontend server is running..."
if curl -s --head http://localhost:3000 > /dev/null; then
    echo "Frontend is running!"
else
    echo "Frontend is not running. Please start the frontend server first."
fi

# Check if backend is running
echo "Checking if backend server is running..."
if curl -s --head http://localhost:8000/docs > /dev/null; then
    echo "Backend is running!"
else
    echo "Backend is not running. Please start the backend server first."
fi

echo ""
echo "Opening application in your default browser..."

# Detect OS and open browser accordingly
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    open http://localhost:3000
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux
    xdg-open http://localhost:3000 &> /dev/null || sensible-browser http://localhost:3000 &> /dev/null || x-www-browser http://localhost:3000 &> /dev/null || gnome-open http://localhost:3000 &> /dev/null || firefox http://localhost:3000 &> /dev/null || google-chrome http://localhost:3000 &> /dev/null
else
    echo "Could not automatically open browser. Please visit http://localhost:3000 manually."
fi

echo ""
echo "==================================================="
echo "Demo Test Instructions"
echo "==================================================="
echo ""
echo "1. You should see the ContentAI dashboard in your browser."
echo "2. Try navigating to different sections using the sidebar:"
echo "   - Trend Discovery"
echo "   - Content Analyzer"
echo "   - Strategy Generator"
echo "   - Competitor Tracker"
echo ""
echo "3. Sample interaction to try:"
echo "   - In Strategy Generator, enter \"skincare content for Gen Z\" in the input field"
echo "   - Click \"Generate Strategy\" to see a mock content strategy"
echo ""
echo "4. To test the backend API directly, visit:"
echo "   - http://localhost:8000/docs"
echo "   - This will open the Swagger UI where you can test all API endpoints"
echo ""
echo "Press Ctrl+C to exit..."
read -r
