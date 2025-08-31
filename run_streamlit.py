#!/usr/bin/env python3
"""
Streamlit App Launcher for Disaster Climate Risk Planner
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Launch the Streamlit app"""
    
    # Check if we're in the right directory
    if not Path("streamlit_app.py").exists():
        print("❌ Error: streamlit_app.py not found!")
        print("Please run this script from the project root directory.")
        sys.exit(1)
    
    # Check if requirements are installed
    try:
        import streamlit
        import plotly
        import pandas
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please install requirements first:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    
    # Set environment variables
    env = os.environ.copy()
    
    # Check for Google API key
    if not env.get('GOOGLE_API_KEY'):
        print("⚠️  Warning: GOOGLE_API_KEY not set")
        print("The app will work but AI analysis features will be limited")
        print("Set your API key: export GOOGLE_API_KEY='your-key-here'")
    
    print("🚀 Launching Disaster Climate Risk Planner Streamlit App...")
    print("📱 The app will open in your default web browser")
    print("🔑 Make sure your Google API key is set for full functionality")
    print("⏹️  Press Ctrl+C to stop the app")
    print()
    
    # Launch Streamlit
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false"
        ], env=env)
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except Exception as e:
        print(f"❌ Error launching app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
