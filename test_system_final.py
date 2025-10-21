#!/usr/bin/env python3
"""
Final comprehensive test for AI Resume Analyzer - Windows compatible
"""
import sys
import os
import json
import tempfile

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

def test_config():
    """Test configuration loading"""
    print("Testing Configuration...")
    try:
        from app.core.config import settings
        assert hasattr(settings, 'DATABASE_URL')
        assert hasattr(settings, 'MAX_FILE_SIZE')
        assert hasattr(settings, 'ALLOWED_FILE_TYPES')
        print("  [OK] Configuration loaded successfully")
        return True
    except Exception as e:
        print(f"  [FAIL] Configuration failed: {e}")
        return False

def test_database():
    """Test database functionality"""
    print("Testing Database...")
    try:
        from app.core.database import create_tables, SessionLocal, Resume
        
        # Create tables
        create_tables()
        print("  [OK] Database tables created")
        
        # Test database session
        db = SessionLocal()
        db.close()
        print("  [OK] Database connection working")
        
        return True
    except Exception as e:
        print(f"  [FAIL] Database failed: {e}")
        return False

def test_ai_analyzer():
    """Test AI analyzer functionality"""
    print("Testing AI Analyzer...")
    try:
        from app.services.ai_analyzer import AIAnalyzer
        
        analyzer = AIAnalyzer()
        
        # Test with sample resume text
        sample_text = """
        John Doe
        Software Engineer
        Email: john.doe@example.com
        Phone: 555-123-4567
        
        Experience:
        2020-2023: Senior Developer at Tech Corp
        - Developed Python applications
        - Worked with JavaScript and React
        - Used AWS and Docker for deployment
        
        Education:
        Bachelor of Computer Science, University of Tech (2018)
        
        Skills: Python, JavaScript, React, AWS, Docker, SQL
        """
        
        result = analyzer.analyze_resume(sample_text)
        
        # Verify required fields
        required_fields = ['skills', 'experience', 'education', 'contact_info', 'overall_score', 'recommendations']
        for field in required_fields:
            assert field in result, f"Missing field: {field}"
        
        # Verify data types
        assert isinstance(result['skills'], list)
        assert isinstance(result['experience'], list)
        assert isinstance(result['education'], list)
        assert isinstance(result['contact_info'], dict)
        assert isinstance(result['overall_score'], (int, float))
        assert isinstance(result['recommendations'], list)
        
        # Verify content detection
        skills_found = any('python' in skill.lower() for skill in result['skills'])
        assert skills_found, "Python skill not detected"
        
        assert result['contact_info']['email'] == 'john.doe@example.com'
        assert result['contact_info']['phone'] == '555-123-4567'
        assert len(result['experience']) > 0
        assert len(result['education']) > 0
        assert result['overall_score'] > 0
        
        print("  [OK] AI Analyzer working correctly")
        print(f"    - Detected {len(result['skills'])} skills")
        print(f"    - Found contact info: {bool(result['contact_info']['email'])}")
        print(f"    - Overall score: {result['overall_score']:.1f}")
        
        return True
    except Exception as e:
        print(f"  [FAIL] AI Analyzer failed: {e}")
        return False

def test_file_processor():
    """Test file processor functionality"""
    print("Testing File Processor...")
    try:
        from app.services.file_processor import FileProcessor
        
        processor = FileProcessor()
        
        # Test with a temporary text file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            test_content = "This is a test resume with Python skills and JavaScript experience."
            f.write(test_content)
            temp_path = f.name
        
        try:
            extracted_text = processor.extract_text(temp_path)
            assert extracted_text == test_content
            print("  [OK] Text file processing working")
        finally:
            os.unlink(temp_path)
        
        # Test error handling
        try:
            processor.extract_text("nonexistent.pdf")
            assert False, "Should have raised FileNotFoundError"
        except FileNotFoundError:
            print("  [OK] Error handling working")
        
        return True
    except Exception as e:
        print(f"  [FAIL] File Processor failed: {e}")
        return False

def test_api_routes():
    """Test API routes"""
    print("Testing API Routes...")
    try:
        from fastapi.testclient import TestClient
        from app.main import app
        
        client = TestClient(app)
        
        # Test health endpoint
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        print("  [OK] Health endpoint working")
        
        # Test root endpoint
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        print("  [OK] Root endpoint working")
        
        # Test resume list endpoint
        response = client.get("/api/resume/")
        assert response.status_code == 200
        print("  [OK] Resume list endpoint working")
        
        return True
    except Exception as e:
        print(f"  [FAIL] API Routes failed: {e}")
        return False

def test_file_upload():
    """Test file upload functionality"""
    print("Testing File Upload...")
    try:
        from fastapi.testclient import TestClient
        from app.main import app
        import io
        
        client = TestClient(app)
        
        # Create a test file content
        test_content = """Jane Smith
Data Scientist
jane.smith@email.com

Skills: Python, Machine Learning, SQL, TensorFlow
Experience: 2019-2023 at Data Corp
Education: Master's in Data Science"""
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(test_content)
            temp_path = f.name
        
        try:
            # Test file upload
            with open(temp_path, 'rb') as f:
                files = {"file": ("test_resume.txt", f, "text/plain")}
                response = client.post("/api/resume/upload", files=files)
            
            if response.status_code == 200:
                data = response.json()
                assert "id" in data
                assert "analysis" in data
                assert "overall_score" in data["analysis"]
                print("  [OK] File upload and analysis working")
                print(f"    - Resume ID: {data['id']}")
                print(f"    - Analysis score: {data['analysis']['overall_score']:.1f}")
                return True
            else:
                print(f"  [FAIL] File upload failed with status {response.status_code}")
                return False
        finally:
            os.unlink(temp_path)
            
    except Exception as e:
        print(f"  [FAIL] File Upload failed: {e}")
        return False

def run_final_test():
    """Run all tests and report results"""
    print("AI Resume Analyzer - Final System Test")
    print("=" * 50)
    
    tests = [
        ("Configuration", test_config),
        ("Database", test_database),
        ("AI Analyzer", test_ai_analyzer),
        ("File Processor", test_file_processor),
        ("API Routes", test_api_routes),
        ("File Upload", test_file_upload),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  [CRASH] {test_name} crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("FINAL TEST RESULTS:")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {test_name}")
        if result:
            passed += 1
    
    accuracy = (passed / total) * 100
    print(f"\nSystem Accuracy: {accuracy:.1f}% ({passed}/{total} tests passed)")
    
    if accuracy == 100:
        print("\nSUCCESS: All systems operational - 100% accuracy achieved!")
        print("The AI Resume Analyzer is ready for production use.")
    elif accuracy >= 80:
        print(f"\nWARNING: System mostly functional but has {total-passed} failing tests")
    else:
        print(f"\nERROR: System has major issues - {total-passed} tests failing")
    
    return accuracy == 100

if __name__ == "__main__":
    success = run_final_test()
    print(f"\nFinal Status: {'READY' if success else 'NEEDS FIXES'}")
    sys.exit(0 if success else 1)