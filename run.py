"""
Quick Start Script for Hotel Management System
Run this file to start the application locally
"""

import os
import sys

def main():
    print("=" * 60)
    print("🏨 Hotel Management System - Starting...")
    print("=" * 60)
    print()
    
    # Check Python version
    if sys.version_info < (3, 9):
        print("❌ Error: Python 3.9 or higher is required")
        print(f"   Current version: {sys.version}")
        sys.exit(1)
    
    print("✅ Python version check passed")
    
    # Check if virtual environment is activated (recommended)
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Warning: Virtual environment not detected")
        print("   It's recommended to use a virtual environment")
        print()
    
    # Check if dependencies are installed
    try:
        import flask
        import flask_cors
        print("✅ Dependencies check passed")
    except ImportError as e:
        print("❌ Error: Missing dependencies")
        print(f"   {e}")
        print()
        print("📦 Installing dependencies...")
        os.system(f"{sys.executable} -m pip install -r requirements.txt")
        print()
    
    # Start the application
    print()
    print("=" * 60)
    print("🚀 Starting Flask Application...")
    print("=" * 60)
    print()
    print("📍 Application will be available at:")
    print("   http://localhost:5000")
    print()
    print("🔐 Default Login Credentials:")
    print("   Username: admin")
    print("   Password: admin123")
    print()
    print("=" * 60)
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    # Import and run the Flask app
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'api'))
    from index import app
    app.run(debug=True, port=5000, host='0.0.0.0')

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print()
        print()
        print("=" * 60)
        print("👋 Server stopped. Thank you for using Hotel Management System!")
        print("=" * 60)
        sys.exit(0)
    except Exception as e:
        print()
        print("=" * 60)
        print(f"❌ Error: {e}")
        print("=" * 60)
        sys.exit(1)
