import re
from typing import Dict, List

class ATSAnalyzer:
    def __init__(self):
        self.ats_keywords = {
            'tech': ['python', 'javascript', 'react', 'aws', 'docker', 'kubernetes'],
            'soft': ['leadership', 'communication', 'teamwork', 'problem-solving']
        }
    
    def analyze_ats_compatibility(self, text: str) -> Dict[str, any]:
        return {
            'keyword_coverage': self._calculate_keyword_coverage(text),
            'formatting_score': self._check_formatting(text),
            'section_completeness': self._check_sections(text),
            'ats_score': self._calculate_ats_score(text)
        }
    
    def _calculate_keyword_coverage(self, text: str) -> float:
        text_lower = text.lower()
        total_keywords = sum(len(keywords) for keywords in self.ats_keywords.values())
        found_keywords = sum(
            1 for keywords in self.ats_keywords.values() 
            for keyword in keywords if keyword in text_lower
        )
        return found_keywords / total_keywords if total_keywords > 0 else 0
    
    def _check_formatting(self, text: str) -> float:
        score = 0.8  # Base score
        if len(re.findall(r'\*|\•|–', text)) > 5:  # Bullet points
            score += 0.1
        if re.search(r'\b\d{4}\b', text):  # Years
            score += 0.1
        return min(1.0, score)
    
    def _check_sections(self, text: str) -> Dict[str, bool]:
        sections = {
            'experience': bool(re.search(r'experience|work|employment', text, re.I)),
            'education': bool(re.search(r'education|degree|university', text, re.I)),
            'skills': bool(re.search(r'skills|technologies|tools', text, re.I)),
            'contact': bool(re.search(r'@|phone|\d{3}[-.]?\d{3}[-.]?\d{4}', text))
        }
        return sections
    
    def _calculate_ats_score(self, text: str) -> float:
        keyword_score = self._calculate_keyword_coverage(text)
        format_score = self._check_formatting(text)
        sections = self._check_sections(text)
        section_score = sum(sections.values()) / len(sections)
        
        return (keyword_score * 0.4 + format_score * 0.3 + section_score * 0.3) * 100
