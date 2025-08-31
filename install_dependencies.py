#!/usr/bin/env python3
"""
Dependency Installation Script for Disaster Climate Risk Planner
Fixes common import issues and ensures all packages are properly installed
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_dependencies():
    """Install all required dependencies"""
    print("🚀 Installing dependencies...")
    
    # Upgrade pip first
    if not run_command("python -m pip install --upgrade pip", "Upgrading pip"):
        return False
    
    # Install core requirements
    if not run_command("pip install -r requirements.txt", "Installing requirements"):
        return False
    
    # Install plotly specifically (common issue)
    if not run_command("pip install plotly>=5.17.0", "Installing plotly"):
        return False
    
    # Install streamlit specifically
    if not run_command("pip install streamlit>=1.28.0", "Installing streamlit"):
        return False
    
    return True

def verify_imports():
    """Verify that all required packages can be imported"""
    print("🔍 Verifying imports...")
    
    required_packages = [
        'streamlit',
        'plotly',
        'pandas',
        'crewai',
        'google.generativeai'
    ]
    
    all_good = True
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} imported successfully")
        except ImportError as e:
            print(f"❌ {package} import failed: {e}")
            all_good = False
    
    return all_good

def main():
    """Main installation process"""
    print("=" * 60)
    print("  Disaster Climate Risk Planner - Dependency Installer")
    print("=" * 60)
    print()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Dependency installation failed")
        sys.exit(1)
    
    # Verify imports
    if not verify_imports():
        print("❌ Some packages failed to import")
        print("   Try running: pip install --force-reinstall -r requirements.txt")
        sys.exit(1)
    
    print()
    print("🎉 All dependencies installed successfully!")
    print()
    print("🚀 You can now run the Streamlit app:")
    print("   python run_streamlit.py")
    print("   or")
    print("   streamlit run streamlit_app.py")
    print()
    print("🔑 Don't forget to set your Google API key:")
    print("   $env:GOOGLE_API_KEY='your-key-here'  # PowerShell")
    print("   set GOOGLE_API_KEY=your-key-here      # Command Prompt")
    print("   export GOOGLE_API_KEY='your-key-here' # Linux/Mac")

if __name__ == "__main__":
    main()
