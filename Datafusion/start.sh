#!/bin/bash
# B2B Data Fusion Engine - Mac/Linux Startup Script

echo ""
echo "========================================"
echo " B2B Data Fusion Engine - Startup"
echo "========================================"
echo ""

# Check if we're in the right directory
if [ ! -d "backend" ]; then
    echo "Error: backend folder not found!"
    echo "Please run this script from the Datafusion directory"
    exit 1
fi

if [ ! -d "frontend" ]; then
    echo "Error: frontend folder not found!"
    echo "Please run this script from the Datafusion directory"
    exit 1
fi

# Start Backend
echo "[1/2] Starting Backend (FastAPI on port 8000)..."
cd backend && python main.py &
BACKEND_PID=$!
sleep 3

# Start Frontend
echo "[2/2] Starting Frontend (React on port 3000)..."
cd ../frontend && npm run dev &
FRONTEND_PID=$!

echo ""
echo "========================================"
echo " Services Starting..."
echo "========================================"
echo ""
echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop services"
echo ""

# Keep the script running
wait
