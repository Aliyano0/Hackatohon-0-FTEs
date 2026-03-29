#!/bin/bash

# AI Employee - File System Watcher Startup Script

echo "🤖 Starting AI Employee File System Watcher..."
echo ""

# Check if we're in the right directory
if [ ! -d "ai-employee-watchers" ]; then
    echo "❌ Error: Must run from project root directory"
    echo "   Current directory: $(pwd)"
    exit 1
fi

# Check if vault exists
if [ ! -d "AI_Employee_Vault" ]; then
    echo "❌ Error: AI_Employee_Vault not found"
    exit 1
fi

echo "✅ Project structure verified"
echo "📁 Vault location: AI_Employee_Vault/"
echo "👀 Monitoring: AI_Employee_Vault/Inbox/"
echo ""
echo "💡 Drop files into the Inbox folder to trigger processing"
echo "🛑 Press Ctrl+C to stop the watcher"
echo ""
echo "---"
echo ""

# Navigate to watcher directory and run
cd ai-employee-watchers
uv run python src/ai_employee_watchers/filesystem_watcher.py
