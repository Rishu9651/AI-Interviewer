"""Interview API endpoints."""

from datetime import datetime
from typing import Dict, List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..models.interview import (
    InterviewSessionCreate, InterviewSessionResponse, 
    InterviewResponse, FeedbackReport
)
from ..services.interview_service import InterviewService

router = APIRouter(prefix="/interview", tags=["interview"])


@router.post("/sessions", response_model=Dict)
async def create_interview_session(
    session_data: InterviewSessionCreate,
    db: Session = Depends(get_db)
):
    """Create a new interview session."""
    
    interview_service = InterviewService()
    
    try:
        session = await interview_service.create_interview_session(
            db=db,
            candidate_name=session_data.candidate_name,
            candidate_email=session_data.candidate_email
        )
        
        return {
            "session_id": session.session_id,
            "candidate_name": session.candidate_name,
            "status": "created",
            "message": "Interview session created successfully"
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create interview session: {str(e)}"
        )


@router.post("/sessions/{session_id}/start", response_model=Dict)
async def start_interview(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Start an interview session."""
    
    interview_service = InterviewService()
    
    try:
        result = await interview_service.start_interview(db=db, session_id=session_id)
        return result
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to start interview: {str(e)}"
        )


@router.get("/sessions/{session_id}/next-question", response_model=Dict)
async def get_next_question(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Get the next question for the interview."""
    
    interview_service = InterviewService()
    
    try:
        question = await interview_service.get_next_question(db=db, session_id=session_id)
        
        if not question:
            return {
                "message": "No more questions available. Interview can be completed.",
                "phase": "ready_for_completion"
            }
        
        return question
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get next question: {str(e)}"
        )


@router.post("/sessions/{session_id}/responses", response_model=Dict)
async def submit_response(
    session_id: str,
    response_data: InterviewResponse,
    db: Session = Depends(get_db)
):
    """Submit a response to a question."""
    
    interview_service = InterviewService()
    
    try:
        result = await interview_service.submit_response(
            db=db,
            session_id=session_id,
            question_id=response_data.question_id,
            response_text=response_data.response_text
        )
        
        return result
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to submit response: {str(e)}"
        )


@router.post("/sessions/{session_id}/complete", response_model=Dict)
async def complete_interview(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Complete the interview and generate final report."""
    
    interview_service = InterviewService()
    
    try:
        result = await interview_service.complete_interview(db=db, session_id=session_id)
        return result
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to complete interview: {str(e)}"
        )


@router.get("/sessions/{session_id}/status", response_model=Dict)
async def get_session_status(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Get the current status of an interview session."""
    
    from ..models.interview import InterviewSession
    
    session = db.query(InterviewSession).filter(
        InterviewSession.session_id == session_id
    ).first()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    return {
        "session_id": session.session_id,
        "candidate_name": session.candidate_name,
        "current_phase": session.current_phase,
        "status": session.status,
        "questions_asked": len(session.questions_asked),
        "final_score": session.final_score,
        "created_at": session.created_at,
        "updated_at": session.updated_at
    }


@router.get("/sessions/{session_id}/report", response_model=Dict)
async def get_interview_report(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Get the final interview report."""
    
    from ..models.interview import InterviewSession
    
    session = db.query(InterviewSession).filter(
        InterviewSession.session_id == session_id
    ).first()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    if session.current_phase != "completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Interview not completed yet"
        )
    
    return {
        "session_id": session.session_id,
        "candidate_name": session.candidate_name,
        "final_score": session.final_score,
        "feedback_report": session.feedback_report,
        "questions_asked": session.questions_asked,
        "responses": session.responses,
        "completed_at": session.end_time
    }
