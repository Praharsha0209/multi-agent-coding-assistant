#!/bin/bash

echo "========================================"
echo " Multi-Agent Coding Assistant"
echo " Starting Web Interface..."
echo "========================================"
echo ""

# Check if streamlit is installed
if ! python -c "import streamlit" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo ""
fi

echo "Launching web interface..."
echo "The app will open in your browser automatically."
echo ""
echo "Press Ctrl+C to stop the server."
echo "========================================"
echo ""

streamlit run app.py
