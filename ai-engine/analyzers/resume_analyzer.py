import re
from typing import Dict, List, Any

class ResumeAnalyzer:
    def __init__(self):
        # Fallback to basic analysis if advanced models aren't available
        self.use_advanced = False
        try:
            import spacy
            from transformers import pipeline
            self.nlp = spacy.load("en_core_web_sm")
            self.sentiment_analyzer = pipeline("sentiment-analysis")
            self.use_advanced = True
        except Exception as e:
            print(f"Advanced NLP models not available, using basic analysis: {e}")
    
    def analyze(self, text: str) -> Dict[str, Any]:
        if self.use_advanced:
            return self._advanced_analyze(text)
        else:
            return self._basic_analyze(text)
    
    def _advanced_analyze(self, text: str) -> Dict[str, Any]:
        doc = self.nlp(text)
        
        return {
            "skills": self._extract_skills(text),
            "experience": self._extract_experience(text),
            "education": self._extract_education(text),
            "contact_info": self._extract_contact_info(text),
            "sentiment": self._analyze_sentiment(text),
            "readability_score": self._calculate_readability(text),
            "keyword_density": self._analyze_keywords(text)
        }
    
    def _basic_analyze(self, text: str) -> Dict[str, Any]:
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
            "kubernetes", "machine learning", "ai", "data science", "tensorflow", "pytorch"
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
        education_keywords = ["bachelor", "master", "phd", "degree", "university", "college"]
        education = []
        for keyword in education_keywords:
            if keyword.lower() in text.lower():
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
    
    def _analyze_sentiment(self, text: str) -> Dict[str, float]:
        if self.use_advanced:
            try:
                result = self.sentiment_analyzer(text[:512])
                return {"label": result[0]["label"], "score": result[0]["score"]}
            except:
                pass
        return {"label": "NEUTRAL", "score": 0.5}
    
    def _calculate_readability(self, text: str) -> float:
        sentences = len(re.split(r'[.!?]+', text))
        words = len(text.split())
        return max(0, min(100, (words / sentences) * 10)) if sentences > 0 else 0
    
    def _analyze_keywords(self, text: str) -> Dict[str, int]:
        words = text.lower().split()
        word_count = {}
        for word in words:
            if len(word) > 3:
                word_count[word] = word_count.get(word, 0) + 1
        return dict(sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:10])