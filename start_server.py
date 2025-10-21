#!/usr/bin/env python3
"""
Production-ready startup script for AI Resume Analyzer
"""
import sys
import os
import subprocess

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

def check_dependencies():
    """Check if required dependencies are installed"""
    print("Checking dependencies...")
    
    required_packages = ['fastapi', 'uvicorn', 'sqlalchemy']
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  [OK] {package}")
        except ImportError:
            print(f"  [MISSING] {package}")
            missing.append(package)
    
    if missing:
        print(f"\nMissing packages: {missing}")
        print("Install with: pip install fastapi uvicorn sqlalchemy")
        return False
    
    return True

def setup_database():
    """Initialize database"""
    print("Setting up database...")
    try:
        from app.core.database import create_tables
        create_tables()
        print("  [OK] Database initialized")
        return True
    except Exception as e:
        print(f"  [FAIL] Database setup failed: {e}")
        return False

def start_server():
    """Start the FastAPI server"""
    print("Starting AI Resume Analyzer server...")
    
    if not check_dependencies():
        return False
    
    if not setup_database():
        return False
    
    print("\nServer starting on http://localhost:8000")
    print("API Documentation: http://localhost:8000/docs")
    print("Health Check: http://localhost:8000/health")
    print("\nPress Ctrl+C to stop the server")
    
    try:
        # Start uvicorn server
        os.chdir(os.path.join(os.path.dirname(__file__), 'backend'))
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "app.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Server error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = start_server()
    sys.exit(0 if success else 1)