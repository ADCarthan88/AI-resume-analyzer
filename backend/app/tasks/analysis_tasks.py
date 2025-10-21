from celery import Celery
from app.services.ai_analyzer import AIAnalyzer
from app.core.config import settings

celery_app = Celery("resume_analyzer", broker=settings.REDIS_URL)

@celery_app.task
def analyze_resume_async(resume_id: int, text: str):
    analyzer = AIAnalyzer()
    analysis = analyzer.analyze_resume(text)
    
    # Update database with results
    from app.core.database import SessionLocal
    from app.models.resume import Resume
    
    db = SessionLocal()
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if resume:
        resume.analysis_results = analysis
        resume.overall_score = analysis.get("overall_score", 0)
        db.commit()
    db.close()
    
    return analysis
