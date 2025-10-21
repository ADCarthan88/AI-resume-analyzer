import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.services.ai_analyzer import AIAnalyzer

def test_ai_analyzer_init():
    analyzer = AIAnalyzer()
    assert analyzer is not None

def test_analyze_empty_text():
    analyzer = AIAnalyzer()
    result = analyzer.analyze_resume("")
    assert "overall_score" in result
    assert result["overall_score"] == 0

def test_analyze_basic_text():
    analyzer = AIAnalyzer()
    text = "John Doe, Software Engineer with Python experience. Email: john@example.com"
    result = analyzer.analyze_resume(text)
    
    assert "skills" in result
    assert "contact_info" in result
    assert "overall_score" in result
    assert "recommendations" in result
    assert isinstance(result["skills"], list)
    assert isinstance(result["recommendations"], list)