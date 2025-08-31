#!/usr/bin/env python3
"""
Python Environment Debugger for Disaster Climate Risk Planner
This script will help identify why plotly isn't importing correctly
"""

import sys
import os
import subprocess
from pathlib import Path

def print_separator(title):
    """Print a formatted separator"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def run_command(command, description):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)

def check_python_info():
    """Check Python version and location"""
    print_separator("Python Environment Information")
    
    print(f"Python Version: {sys.version}")
    print(f"Python Executable: {sys.executable}")
    print(f"Python Path: {sys.path[0]}")
    print(f"Platform: {sys.platform}")
    
    # Check if we're in a virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Running in virtual environment")
    else:
        print("⚠️  Not running in virtual environment")

def check_pip_info():
    """Check pip information"""
    print_separator("Pip Information")
    
    success, stdout, stderr = run_command("python -m pip --version", "pip version")
    if success:
        print(f"✅ Pip: {stdout.strip()}")
    else:
        print(f"❌ Pip error: {stderr}")
        return False
    
    # Check pip list
    success, stdout, stderr = run_command("python -m pip list", "pip list")
    if success:
        packages = stdout.split('\n')
        plotly_found = any('plotly' in pkg.lower() for pkg in packages)
        streamlit_found = any('streamlit' in pkg.lower() for pkg in packages)
        
        print(f"Plotly installed: {'✅' if plotly_found else '❌'}")
        print(f"Streamlit installed: {'✅' if streamlit_found else '❌'}")
        
        if plotly_found:
            for pkg in packages:
                if 'plotly' in pkg.lower():
                    print(f"  Found: {pkg.strip()}")
    else:
        print(f"❌ Could not get pip list: {stderr}")
    
    return True

def check_import_issues():
    """Check specific import issues"""
    print_separator("Import Testing")
    
    packages_to_test = [
        ('plotly', 'plotly'),
        ('streamlit', 'streamlit'),
        ('pandas', 'pandas'),
        ('PIL', 'pillow'),
        ('crewai', 'crewai'),
        ('google.generativeai', 'google-generativeai')
    ]
    
    for import_name, package_name in packages_to_test:
        try:
            __import__(import_name)
            print(f"✅ {package_name} imports successfully")
        except ImportError as e:
            print(f"❌ {package_name} import failed: {e}")
        except Exception as e:
            print(f"⚠️  {package_name} unexpected error: {e}")

def check_environment_variables():
    """Check environment variables"""
    print_separator("Environment Variables")
    
    important_vars = ['PATH', 'PYTHONPATH', 'PYTHONHOME', 'VIRTUAL_ENV']
    for var in important_vars:
        value = os.environ.get(var, 'Not set')
        if var == 'PATH':
            # Show first few PATH entries
            path_parts = value.split(os.pathsep)
            print(f"{var}: {path_parts[0] if path_parts else 'Empty'}")
            if len(path_parts) > 1:
                print(f"  ... and {len(path_parts)-1} more entries")
        else:
            print(f"{var}: {value}")

def suggest_fixes():
    """Suggest fixes based on the analysis"""
    print_separator("Suggested Fixes")
    
    print("Based on the analysis above, here are the recommended fixes:")
    print()
    
    print("1. 🚀 Try the advanced plotly fix:")
    print("   Double-click: fix_plotly_advanced.bat")
    print()
    
    print("2. 🔧 Use the dependency installer:")
    print("   python install_dependencies.py")
    print()
    
    print("3. 🧹 Clean installation:")
    print("   pip uninstall plotly streamlit pandas -y")
    print("   pip install -r requirements.txt")
    print()
    
    print("4. 🌍 Check for multiple Python installations:")
    print("   where python")
    print("   python -c \"import sys; print(sys.executable)\"")
    print()
    
    print("5. 🔄 Restart your terminal/command prompt after installation")
    print()
    
    print("6. 📁 Ensure you're running from the project root directory")
    print("   Current directory:", os.getcwd())
    print("   Expected files:", [f.name for f in Path('.').glob('*.py')])

def main():
    """Main debug function"""
    print("🐍 Python Environment Debugger")
    print("This will help identify why plotly isn't importing correctly")
    
    check_python_info()
    check_pip_info()
    check_import_issues()
    check_environment_variables()
    suggest_fixes()
    
    print("\n" + "=" * 60)
    print("  Debug Complete - Check the output above for issues")
    print("=" * 60)

if __name__ == "__main__":
    main()
