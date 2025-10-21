#!/usr/bin/env python3
import sys
import os

def test_basic_functionality():
    """Test basic functionality without emojis"""
    print("AI Resume Analyzer - Testing")
    print("=" * 40)
    
    # Test 1: Check if main files exist
    print("\n1. Checking core files...")
    core_files = [
        "backend/app/main.py",
        "backend/app/core/config.py", 
        "requirements.txt"
    ]
    
    for file_path in core_files:
        if os.path.exists(file_path):
            print(f"OK: {file_path}")
        else:
            print(f"MISSING: {file_path}")
    
    # Test 2: Try importing main modules
    print("\n2. Testing imports...")
    try:
        sys.path.append("backend")
        from app.core.config import Settings
        print("OK: Config import successful")
    except Exception as e:
        print(f"ERROR: Config import failed - {e}")
    
    try:
        from app.services.ai_analyzer import AIAnalyzer
        analyzer = AIAnalyzer()
        result = analyzer.analyze_resume("Test resume with Python skills")
        print("OK: AI Analyzer working")
        print(f"    Sample analysis keys: {list(result.keys())}")
    except Exception as e:
        print(f"ERROR: AI Analyzer failed - {e}")
    
    # Test 3: Test file processor
    print("\n3. Testing file processor...")
    try:
        from app.services.file_processor import FileProcessor
        processor = FileProcessor()
        print("OK: File processor initialized")
    except Exception as e:
        print(f"ERROR: File processor failed - {e}")
    
    print("\n" + "=" * 40)
    print("Basic functionality test completed")

if __name__ == "__main__":
    test_basic_functionality()