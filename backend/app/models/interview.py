"""Interview-related database models."""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
from sqlalchemy import Column, Integer, String, DateTime, Text, JSON, Float, Boolean
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from ..core.database import Base


class InterviewPhase(str, Enum):
    """Interview phases."""
    NOT_STARTED = "not_started"
    INTRODUCTION = "introduction"
    QUESTION_ROUND = "question_round"
    EVALUATION = "evaluation"
    FINAL_EVALUATION = "final_evaluation"
    FEEDBACK_GENERATION = "feedback_generation"
    COMPLETED = "completed"


class QuestionCategory(str, Enum):
    """Question categories."""
    BASIC_OPERATIONS = "basic_operations"
    FORMULAS_FUNCTIONS = "formulas_functions"
    DATA_ANALYSIS = "data_analysis"
    ADVANCED_FEATURES = "advanced_features"
    SCENARIO_BASED = "scenario_based"


class DifficultyLevel(str, Enum):
    """Difficulty levels."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class SessionStatus(str, Enum):
    """Session status."""
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    ABANDONED = "abandoned"


class InterviewSession(Base):
    """Interview session database model."""
    __tablename__ = "interview_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True, nullable=False)
    candidate_name = Column(String, nullable=False)
    candidate_email = Column(String, nullable=True)
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    current_phase = Column(String, default=InterviewPhase.NOT_STARTED)
    status = Column(String, default=SessionStatus.ACTIVE)
    questions_asked = Column(JSON, default=list)
    responses = Column(JSON, default=list)
    evaluation_metrics = Column(JSON, default=dict)
    final_score = Column(Float, nullable=True)
    feedback_report = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Question(Base):
    """Question database model."""
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(String, unique=True, index=True, nullable=False)
    category = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)
    question_text = Column(Text, nullable=False)
    expected_keywords = Column(JSON, default=list)
    evaluation_criteria = Column(JSON, default=dict)
    follow_up_questions = Column(JSON, default=list)
    sample_answers = Column(JSON, default=list)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Pydantic models for API
class QuestionCreate(BaseModel):
    """Question creation model."""
    question_id: str
    category: QuestionCategory
    difficulty: DifficultyLevel
    question_text: str
    expected_keywords: List[str] = []
    evaluation_criteria: Dict[str, str] = {}
    follow_up_questions: List[str] = []
    sample_answers: List[str] = []


class QuestionResponse(BaseModel):
    """Question response model."""
    question_id: str
    question_text: str
    category: QuestionCategory
    difficulty: DifficultyLevel


class InterviewResponse(BaseModel):
    """Interview response model."""
    response_text: str
    question_id: str
    timestamp: datetime


class EvaluationMetrics(BaseModel):
    """Evaluation metrics model."""
    technical_accuracy: float
    problem_solving_approach: float
    efficiency_best_practices: float
    communication_clarity: float
    overall_score: float


class InterviewSessionCreate(BaseModel):
    """Interview session creation model."""
    candidate_name: str
    candidate_email: Optional[str] = None


class InterviewSessionResponse(BaseModel):
    """Interview session response model."""
    session_id: str
    candidate_name: str
    current_phase: InterviewPhase
    status: SessionStatus
    questions_asked: List[str]
    final_score: Optional[float]
    feedback_report: Optional[str]
    created_at: datetime


class FeedbackReport(BaseModel):
    """Feedback report model."""
    overall_score: float
    strengths: List[str]
    areas_for_improvement: List[str]
    detailed_evaluation: Dict[str, float]
    recommendation: str
    next_steps: List[str]
