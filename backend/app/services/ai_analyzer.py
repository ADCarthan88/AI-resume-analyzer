import sys
import os
import re
from typing import Dict, Any, List

class SimpleResumeAnalyzer:
    """Simplified analyzer that doesn't require external AI libraries"""
    
    def analyze(self, text: str) -> Dict[str, Any]:
        return {
            "skills": self._extract_skills(text),
            "experience": self._extract_experience(text),
            "education": self._extract_education(text),
            "contact_info": self._extract_contact_info(text),
            "sentiment": {"label": "NEUTRAL", "score": 0.5},
            "readability_score": self._calculate_readability(text),
            "keyword_density": self._analyze_keywords(text)
        }
    
    def _extract_skills(self, text: str) -> List[str]:
        tech_skills = [
            "python", "javascript", "java", "react", "node.js", "sql", "aws", "docker",
            "kubernetes", "machine learning", "ai", "data science", "tensorflow", "pytorch",
            "html", "css", "git", "linux", "mongodb", "postgresql"
        ]
        found_skills = []
        text_lower = text.lower()
        for skill in tech_skills:
            if skill in text_lower:
                found_skills.append(skill)
        return found_skills
    
    def _extract_experience(self, text: str) -> List[Dict[str, str]]:
        experience_pattern = r'(\d{4})\s*[-–]\s*(\d{4}|present|current)'
        matches = re.findall(experience_pattern, text, re.IGNORECASE)
        return [{"start": match[0], "end": match[1]} for match in matches]
    
    def _extract_education(self, text: str) -> List[str]:
        education_keywords = ["bachelor", "master", "phd", "degree", "university", "college", "diploma"]
        education = []
        text_lower = text.lower()
        for keyword in education_keywords:
            if keyword in text_lower:
                education.append(keyword)
        return list(set(education))
    
    def _extract_contact_info(self, text: str) -> Dict[str, str]:
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        
        email = re.search(email_pattern, text)
        phone = re.search(phone_pattern, text)
        
        return {
            "email": email.group() if email else None,
            "phone": phone.group() if phone else None
        }
    
    def _calculate_readability(self, text: str) -> float:
        sentences = len(re.split(r'[.!?]+', text))
        words = len(text.split())
        if sentences == 0:
            return 0
        avg_words_per_sentence = words / sentences
        # Simple readability score (0-100)
        return max(0, min(100, 100 - (avg_words_per_sentence - 15) * 2))
    
    def _analyze_keywords(self, text: str) -> Dict[str, int]:
        words = re.findall(r'\b\w{4,}\b', text.lower())
        word_count = {}
        for word in words:
            word_count[word] = word_count.get(word, 0) + 1
        return dict(sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:10])

class SimpleResumeScorer:
    """Simplified scorer for resume analysis"""
    
    def __init__(self):
        self.weights = {
            "skills": 0.3,
            "experience": 0.25,
            "education": 0.2,
            "contact": 0.1,  # Fixed key name
            "readability": 0.1,
            "sentiment": 0.05
        }
    
    def calculate_score(self, analysis: Dict[str, Any]) -> Dict[str, float]:
        scores = {
            "skills_score": self._score_skills(analysis.get("skills", [])),
            "experience_score": self._score_experience(analysis.get("experience", [])),
            "education_score": self._score_education(analysis.get("education", [])),
            "contact_score": self._score_contact(analysis.get("contact_info", {})),  # Fixed key name
            "readability_score": analysis.get("readability_score", 0) / 100,
            "sentiment_score": 0.5  # Neutral score
        }
        
        overall_score = sum(
            scores[f"{key}_score"] * weight 
            for key, weight in self.weights.items()
        ) * 100
        
        scores["overall_score"] = min(100, max(0, overall_score))
        return scores
    
    def _score_skills(self, skills: list) -> float:
        return min(1.0, len(skills) / 8)  # Max score at 8 skills
    
    def _score_experience(self, experience: list) -> float:
        return min(1.0, len(experience) / 3)  # Max score at 3 experiences
    
    def _score_education(self, education: list) -> float:
        return min(1.0, len(education) / 2)  # Max score at 2 education entries
    
    def _score_contact(self, contact: dict) -> float:
        score = 0
        if contact.get("email"):
            score += 0.6
        if contact.get("phone"):
            score += 0.4
        return score

class AIAnalyzer:
    """Main AI analyzer class with fallback to simple analysis"""
    
    def __init__(self):
        self.analyzer = SimpleResumeAnalyzer()
        self.scorer = SimpleResumeScorer()
    
    def analyze_resume(self, text: str) -> Dict[str, Any]:
        if not text or not text.strip():
            return self._get_default_analysis()
        
        try:
            analysis = self.analyzer.analyze(text)
            scores = self.scorer.calculate_score(analysis)
            
            return {
                **analysis,
                **scores,
                "recommendations": self._generate_recommendations(analysis, scores)
            }
        except Exception as e:
            print(f"Analysis error: {e}")
            return self._get_default_analysis()
    
    def _get_default_analysis(self) -> Dict[str, Any]:
        return {
            "skills": [],
            "experience": [],
            "education": [],
            "contact_info": {"email": None, "phone": None},
            "overall_score": 0,
            "recommendations": ["Please upload a valid resume file"]
        }
    
    def _generate_recommendations(self, analysis: Dict[str, Any], scores: Dict[str, float]) -> List[str]:
        recommendations = []
        
        if scores.get("skills_score", 0) < 0.5:
            recommendations.append("Add more relevant technical skills")
        
        if scores.get("experience_score", 0) < 0.3:
            recommendations.append("Include more work experience details with dates")
        
        if not analysis.get("contact_info", {}).get("email"):
            recommendations.append("Add professional email address")
        
        if not analysis.get("contact_info", {}).get("phone"):
            recommendations.append("Add phone number")
        
        if scores.get("readability_score", 0) < 0.6:
            recommendations.append("Improve resume formatting and readability")
        
        if len(analysis.get("education", [])) == 0:
            recommendations.append("Include education background")
        
        return recommendations if recommendations else ["Resume looks comprehensive!"]