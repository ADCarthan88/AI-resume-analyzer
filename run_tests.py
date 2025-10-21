#!/usr/bin/env python3
import subprocess
import sys
import os

def run_tests():
    """Run all tests and return results"""
    print("🧪 Running AI Resume Analyzer Tests...")
    print("=" * 50)
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), "backend")
    
    try:
        # Run pytest
        result = subprocess.run([
            sys.executable, "-m", "pytest", 
            "tests/", "-v", "--tb=short"
        ], cwd=backend_dir, capture_output=True, text=True)
        
        print("STDOUT:")
        print(result.stdout)
        
        if result.stderr:
            print("STDERR:")
            print(result.stderr)
        
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print("❌ Some tests failed!")
            return False
            
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

def check_imports():
    """Check if all critical imports work"""
    print("\n🔍 Checking Critical Imports...")
    print("=" * 50)
    
    imports_to_test = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "uvicorn"),
        ("sqlalchemy", "SQLAlchemy"),
        ("pydantic", "Pydantic"),
    ]
    
    all_good = True
    for module, name in imports_to_test:
        try:
            __import__(module)
            print(f"✅ {name} - OK")
        except ImportError as e:
            print(f"❌ {name} - MISSING: {e}")
            all_good = False
    
    return all_good

def validate_structure():
    """Validate project structure"""
    print("\n📁 Validating Project Structure...")
    print("=" * 50)
    
    required_files = [
        "backend/app/main.py",
        "backend/app/core/config.py",
        "backend/app/core/database.py",
        "backend/app/models/resume.py",
        "backend/app/api/routes/resume.py",
        "backend/app/services/file_processor.py",
        "backend/app/services/ai_analyzer.py",
        "ai-engine/analyzers/resume_analyzer.py",
        "ai-engine/scorers/resume_scorer.py",
        "file-processor/parsers/pdf_parser.py",
        "file-processor/parsers/docx_parser.py",
    ]
    
    all_good = True
    for file_path in required_files:
        full_path = os.path.join(os.path.dirname(__file__), file_path)
        if os.path.exists(full_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            all_good = False
    
    return all_good

if __name__ == "__main__":
    print("🚀 AI Resume Analyzer - Comprehensive Testing")
    print("=" * 60)
    
    structure_ok = validate_structure()
    imports_ok = check_imports()
    tests_ok = run_tests()
    
    print("\n📊 Final Results:")
    print("=" * 50)
    print(f"Project Structure: {'✅ PASS' if structure_ok else '❌ FAIL'}")
    print(f"Critical Imports:  {'✅ PASS' if imports_ok else '❌ FAIL'}")
    print(f"Unit Tests:        {'✅ PASS' if tests_ok else '❌ FAIL'}")
    
    overall_success = structure_ok and imports_ok and tests_ok
    print(f"\nOverall Status:    {'✅ 100% READY' if overall_success else '❌ NEEDS FIXES'}")
    
    if not overall_success:
        print("\n💡 To fix issues:")
        print("1. Install missing dependencies: pip install -r requirements.txt")
        print("2. Ensure all files are in correct locations")
        print("3. Check Python path and module imports")
    
    sys.exit(0 if overall_success else 1)