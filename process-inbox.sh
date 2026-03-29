#!/bin/bash

# AI Employee - Manual Processor for WSL
# Use this instead of the watcher when running in WSL

echo "🤖 Processing AI Employee Inbox..."
echo ""

cd ai-employee-watchers
uv run python test_process_inbox.py

echo ""
echo "✅ Processing complete!"
echo "📊 Check Dashboard.md for updated status"
