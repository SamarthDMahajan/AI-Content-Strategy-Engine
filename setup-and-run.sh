#!/bin/bash

echo "==================================================="
echo "ContentAI - AI-Powered Content Strategy Platform"
echo "==================================================="
echo ""
echo "This script will set up and run both the frontend and backend components."
echo ""

# Check for Node.js
if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js is not installed or not in PATH."
    echo "Please install Node.js v14+ from https://nodejs.org/"
    exit 1
fi

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH."
    echo "Please install Python v3.8+ from https://www.python.org/"
    exit 1
fi

echo "Prerequisites check passed!"
echo ""

# Ask user what they want to do
echo "What would you like to do?"
echo "1. Set up and run both frontend and backend"
echo "2. Set up and run frontend only"
echo "3. Set up and run backend only"
echo "4. Exit"
echo ""

read -p "Enter your choice (1-4): " choice

setup_frontend() {
    echo ""
    echo "==================================================="
    echo "Setting up Frontend"
    echo "==================================================="
    echo ""
    cd content-strategy-ai/frontend
    echo "Installing frontend dependencies..."
    npm install
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install frontend dependencies."
        exit 1
    fi
    echo "Frontend setup completed successfully!"
    cd ../..
}

setup_backend() {
    echo ""
    echo "==================================================="
    echo "Setting up Backend"
    echo "==================================================="
    echo ""
    cd content-strategy-ai/backend
    echo "Installing backend dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install backend dependencies."
        exit 1
    fi
    echo "Backend setup completed successfully!"
    cd ../..
}

run_frontend() {
    echo ""
    echo "==================================================="
    echo "Starting Frontend Server"
    echo "==================================================="
    echo ""
    echo "The frontend will be available at http://localhost:3000"
    echo ""
    cd content-strategy-ai/frontend
    npm start &
    FRONTEND_PID=$!
    cd ../..
}

run_backend() {
    echo ""
    echo "==================================================="
    echo "Starting Backend Server"
    echo "==================================================="
    echo ""
    echo "The backend API will be available at http://localhost:8000"
    echo "API documentation will be available at http://localhost:8000/docs"
    echo ""
    cd content-strategy-ai/backend
    python3 run.py &
    BACKEND_PID=$!
    cd ../..
}

run_both() {
    echo ""
    echo "==================================================="
    echo "Starting Both Servers"
    echo "==================================================="
    echo ""
    echo "The frontend will be available at http://localhost:3000"
    echo "The backend API will be available at http://localhost:8000"
    echo "API documentation will be available at http://localhost:8000/docs"
    echo ""
    run_backend
    run_frontend
    echo ""
    echo "Both servers are now running!"
    echo ""
    echo "Press Ctrl+C to stop all servers..."
    
    # Wait for user to press Ctrl+C
    trap "kill $FRONTEND_PID $BACKEND_PID 2>/dev/null; echo ''; echo 'All servers stopped.'; exit 0" INT
    wait
}

case $choice in
    1)
        setup_frontend
        setup_backend
        run_both
        ;;
    2)
        setup_frontend
        run_frontend
        echo "Press Ctrl+C to stop the server..."
        wait $FRONTEND_PID
        ;;
    3)
        setup_backend
        run_backend
        echo "Press Ctrl+C to stop the server..."
        wait $BACKEND_PID
        ;;
    4)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo "Invalid choice. Exiting..."
        exit 1
        ;;
esac
