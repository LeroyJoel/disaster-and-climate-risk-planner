#!/usr/bin/env python3
"""
Simple Plotly Test Script
Run this to see exactly what's happening with plotly imports
"""

print("🔍 Testing Plotly Import...")
print("=" * 40)

try:
    print("1. Testing basic plotly import...")
    import plotly
    print(f"   ✅ Success! Plotly version: {plotly.__version__}")
except ImportError as e:
    print(f"   ❌ ImportError: {e}")
except Exception as e:
    print(f"   ⚠️  Unexpected error: {e}")

try:
    print("\n2. Testing plotly.express...")
    import plotly.express as px
    print("   ✅ plotly.express imported successfully")
except ImportError as e:
    print(f"   ❌ ImportError: {e}")
except Exception as e:
    print(f"   ⚠️  Unexpected error: {e}")

try:
    print("\n3. Testing plotly.graph_objects...")
    import plotly.graph_objects as go
    print("   ✅ plotly.graph_objects imported successfully")
except ImportError as e:
    print(f"   ❌ ImportError: {e}")
except Exception as e:
    print(f"   ⚠️  Unexpected error: {e}")

print("\n" + "=" * 40)
print("Test complete!")

if 'plotly' in locals():
    print("✅ Plotly is working correctly")
else:
    print("❌ Plotly import failed")
    print("\n💡 Try these fixes:")
    print("   1. Double-click: fix_plotly_advanced.bat")
    print("   2. Run: python install_dependencies.py")
    print("   3. Run: python debug_python_env.py")
