from typing import Dict, Any

class ResumeScorer:
    def __init__(self):
        self.weights = {
            "skills": 0.3,
            "experience": 0.25,
            "education": 0.2,
            "contact_info": 0.1,
            "readability": 0.1,
            "sentiment": 0.05
        }
    
    def calculate_score(self, analysis: Dict[str, Any]) -> Dict[str, float]:
        scores = {
            "skills_score": self._score_skills(analysis.get("skills", [])),
            "experience_score": self._score_experience(analysis.get("experience", [])),
            "education_score": self._score_education(analysis.get("education", [])),
            "contact_score": self._score_contact(analysis.get("contact_info", {})),
            "readability_score": analysis.get("readability_score", 0) / 100,
            "sentiment_score": self._score_sentiment(analysis.get("sentiment", {}))
        }
        
        overall_score = sum(
            scores[f"{key}_score"] * weight 
            for key, weight in self.weights.items()
        ) * 100
        
        scores["overall_score"] = min(100, max(0, overall_score))
        return scores
    
    def _score_skills(self, skills: list) -> float:
        return min(1.0, len(skills) / 10)
    
    def _score_experience(self, experience: list) -> float:
        return min(1.0, len(experience) / 5)
    
    def _score_education(self, education: list) -> float:
        return min(1.0, len(education) / 3)
    
    def _score_contact(self, contact: dict) -> float:
        score = 0
        if contact.get("email"):
            score += 0.6
        if contact.get("phone"):
            score += 0.4
        return score
    
    def _score_sentiment(self, sentiment: dict) -> float:
        if sentiment.get("label") == "POSITIVE":
            return sentiment.get("score", 0)
        return 1 - sentiment.get("score", 0)
