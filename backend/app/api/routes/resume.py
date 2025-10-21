import os
import uuid
import json
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db, Resume
from app.services.file_processor import FileProcessor
from app.services.ai_analyzer import AIAnalyzer
from app.core.config import settings

router = APIRouter()

@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Validate file size
    if hasattr(file, 'size') and file.size and file.size > settings.MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large")
    
    # Validate file type
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
    
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in settings.ALLOWED_FILE_TYPES:
        raise HTTPException(status_code=400, detail=f"Invalid file type. Allowed: {settings.ALLOWED_FILE_TYPES}")
    
    # Generate unique filename
    file_id = str(uuid.uuid4())
    file_path = os.path.join(settings.UPLOAD_DIR, f"{file_id}{file_ext}")
    
    # Save file
    try:
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")
    
    # Process file
    try:
        processor = FileProcessor()
        extracted_text = processor.extract_text(file_path)
        
        analyzer = AIAnalyzer()
        analysis = analyzer.analyze_resume(extracted_text)
        
        # Create resume record
        resume = Resume(
            filename=file.filename,
            file_path=file_path,
            user_id="anonymous",  # In production, get from auth
            extracted_text=extracted_text,
            analysis_results=json.dumps(analysis),  # Store as JSON string
            overall_score=analysis.get("overall_score", 0)
        )
        
        db.add(resume)
        db.commit()
        db.refresh(resume)
        
        return {
            "id": resume.id,
            "filename": resume.filename,
            "analysis": analysis,
            "message": "Resume uploaded and analyzed successfully"
        }
        
    except Exception as e:
        # Clean up file if processing fails
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

@router.get("/{resume_id}")
async def get_resume(resume_id: int, db: Session = Depends(get_db)):
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Parse analysis results
    try:
        analysis_results = json.loads(resume.analysis_results) if resume.analysis_results else {}
    except:
        analysis_results = {}
    
    return {
        "id": resume.id,
        "filename": resume.filename,
        "overall_score": resume.overall_score,
        "analysis": analysis_results,
        "created_at": resume.created_at
    }

@router.get("/")
async def list_resumes(db: Session = Depends(get_db)):
    resumes = db.query(Resume).order_by(Resume.created_at.desc()).limit(10).all()
    return [
        {
            "id": resume.id,
            "filename": resume.filename,
            "overall_score": resume.overall_score,
            "created_at": resume.created_at
        }
        for resume in resumes
    ]