#!/bin/bash

# Finding MySelf Network One-Click Startup Script

# 1. Configuration
PROJECT_DIR="finding_myself_network"

if [ -f "$PROJECT_DIR/.env" ]; then
    echo "🔑 Loading environment variables from $PROJECT_DIR/.env..."
    export $(grep -v '^#' "$PROJECT_DIR/.env" | xargs)
else
    echo "⚠️  Warning: $PROJECT_DIR/.env file not found. Please ensure credentials are set."
fi

echo "🚀 Restarting Finding MySelf Network..."

# Function to kill all background processes on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down all components..."
    pkill -f "archivist.py"
    pkill -f "profiler.py"
    pkill -f "guide.py"
    pkill -f "openagents"
    exit
}

trap cleanup SIGINT SIGTERM

# 1.5 Cleanup existing OpenAgents processes to avoid port conflicts
echo "🧹 Cleaning up existing OpenAgents processes..."
pkill -f "openagents" || true
pkill -f "archivist.py" || true
pkill -f "profiler.py" || true
pkill -f "guide.py" || true
sleep 2

# 2. Start OpenAgents Network (Server)
echo "🌐 Starting OpenAgents Network (Backend on 8700)..."
cd $PROJECT_DIR
export PYTHONPATH=$PYTHONPATH:$(pwd)
uv run openagents network start . > network.log 2>&1 &
sleep 5

# 3. Start OpenAgents Studio (Frontend)
echo "🎨 Starting OpenAgents Studio (UI on 8050)..."
uv run openagents studio --no-browser > studio.log 2>&1 &
sleep 5

# 4. Start Agents
echo "📂 Starting Archivist Agent..."
uv run python agents/archivist.py > archivist.log 2>&1 &

echo "📊 Starting Profiler Agent..."
uv run python agents/profiler.py > profiler.log 2>&1 &

echo "✨ Starting Guide Agent..."
uv run python agents/guide.py > guide.log 2>&1 &

echo ""
echo "✅ All components are running!"
echo "🌐 OpenAgents Studio: http://localhost:8050/"
echo "📝 Logs: $PROJECT_DIR/{network,studio,archivist,profiler,guide}.log"
echo "⌨️  Press Ctrl+C to stop all components."

# Keep the script running to catch Ctrl+C
wait
