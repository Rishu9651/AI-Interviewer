"""Interview orchestration service."""

import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from sqlalchemy.orm import Session
from ..models.interview import (
    InterviewSession, Question, InterviewPhase, QuestionCategory, 
    DifficultyLevel, SessionStatus
)
from .openai_service import OpenAIService
from .question_bank_service import QuestionBankService


class InterviewService:
    """Service for managing interview sessions."""
    
    def __init__(self):
        self.openai_service = OpenAIService()
        self.question_bank_service = QuestionBankService()
    
    async def create_interview_session(
        self, 
        db: Session, 
        candidate_name: str, 
        candidate_email: Optional[str] = None
    ) -> InterviewSession:
        """Create a new interview session."""
        
        session_id = str(uuid.uuid4())
        
        session = InterviewSession(
            session_id=session_id,
            candidate_name=candidate_name,
            candidate_email=candidate_email,
            current_phase=InterviewPhase.NOT_STARTED,
            status=SessionStatus.ACTIVE
        )
        
        db.add(session)
        db.commit()
        db.refresh(session)
        
        return session
    
    async def start_interview(self, db: Session, session_id: str) -> Dict:
        """Start the interview with introduction."""
        
        session = db.query(InterviewSession).filter(
            InterviewSession.session_id == session_id
        ).first()
        
        if not session:
            raise ValueError("Session not found")
        
        session.current_phase = InterviewPhase.INTRODUCTION
        session.updated_at = datetime.utcnow()
        db.commit()
        
        return {
            "message": "Welcome to the Excel Mock Interview! I'm your AI interviewer. Let's begin with a few questions to assess your Excel skills. Are you ready to start?",
            "phase": session.current_phase,
            "session_id": session_id
        }
    
    async def get_next_question(
        self, 
        db: Session, 
        session_id: str
    ) -> Optional[Dict]:
        """Get the next question for the interview."""
        
        session = db.query(InterviewSession).filter(
            InterviewSession.session_id == session_id
        ).first()
        
        if not session:
            raise ValueError("Session not found")
        
        # Check if we've reached the maximum number of questions
        if len(session.questions_asked) >= 8:
            return None
        
        # Determine difficulty based on previous performance
        difficulty = self._determine_difficulty(session)
        
        # Select question category
        category = self._select_category(session)
        
        # Validate category before proceeding
        if category not in self.question_bank_service.questions:
            raise ValueError(f"Invalid category: {category}")

        # Debugging log for category and available questions
        print(f"Selected category: {category}")
        print(f"Available categories: {list(self.question_bank_service.questions.keys())}")
        
        # Get question from bank or generate new one
        question = await self.question_bank_service.get_question(
            category=category,
            difficulty=difficulty,
            exclude_questions=session.questions_asked
        )
        
        if not question:
            # Generate new question if not in bank
            question_data = await self.openai_service.generate_question(
                category=category,
                difficulty=difficulty,
                previous_questions=session.questions_asked
            )
            
            question = {
                "question_id": str(uuid.uuid4()),
                "question_text": question_data["question_text"],
                "category": category,
                "difficulty": difficulty,
                "expected_keywords": question_data["expected_keywords"],
                "evaluation_criteria": question_data["evaluation_criteria"],
                "follow_up_questions": question_data["follow_up_questions"],
                "sample_answers": question_data["sample_answers"]
            }
        
        # Update session
        session.questions_asked.append(question["question_id"])
        session.current_phase = InterviewPhase.QUESTION_ROUND
        session.updated_at = datetime.utcnow()
        db.commit()
        
        return {
            "question_id": question["question_id"],
            "question_text": question["question_text"],
            "category": question["category"],
            "difficulty": question["difficulty"],
            "phase": session.current_phase
        }
    
    async def submit_response(
        self, 
        db: Session, 
        session_id: str, 
        question_id: str, 
        response_text: str
    ) -> Dict:
        """Submit and evaluate a response."""
        
        session = db.query(InterviewSession).filter(
            InterviewSession.session_id == session_id
        ).first()
        
        if not session:
            raise ValueError("Session not found")
        
        # Get question details
        question = await self.question_bank_service.get_question_by_id(question_id)
        
        if not question:
            raise ValueError("Question not found")
        
        # Evaluate response
        evaluation = await self.openai_service.evaluate_response(
            question=question["question_text"],
            response=response_text,
            expected_keywords=question["expected_keywords"],
            evaluation_criteria=question["evaluation_criteria"]
        )
        
        # Store response and evaluation
        response_data = {
            "question_id": question_id,
            "response_text": response_text,
            "timestamp": datetime.utcnow().isoformat(),
            "evaluation": evaluation
        }
        
        session.responses.append(response_data)
        session.current_phase = InterviewPhase.EVALUATION
        session.updated_at = datetime.utcnow()
        db.commit()
        
        return {
            "evaluation": evaluation,
            "phase": session.current_phase,
            "message": "Response received and evaluated. Let's continue with the next question."
        }
    
    async def complete_interview(self, db: Session, session_id: str) -> Dict:
        """Complete the interview and generate final report."""
        
        session = db.query(InterviewSession).filter(
            InterviewSession.session_id == session_id
        ).first()
        
        if not session:
            raise ValueError("Session not found")
        
        session.current_phase = InterviewPhase.FINAL_EVALUATION
        session.updated_at = datetime.utcnow()
        db.commit()
        
        # Generate comprehensive feedback report
        feedback_report = await self.openai_service.generate_feedback_report(
            session_data={
                "candidate_name": session.candidate_name,
                "questions_asked": session.questions_asked,
                "responses": session.responses
            },
            evaluation_history=session.responses
        )
        
        # Calculate final score
        final_score = self._calculate_final_score(session.responses)
        
        # Update session
        session.final_score = final_score
        session.feedback_report = str(feedback_report)
        session.current_phase = InterviewPhase.COMPLETED
        session.status = SessionStatus.COMPLETED
        session.end_time = datetime.utcnow()
        session.updated_at = datetime.utcnow()
        db.commit()
        
        return {
            "final_score": final_score,
            "feedback_report": feedback_report,
            "phase": session.current_phase,
            "message": "Interview completed! Thank you for participating."
        }
    
    def _determine_difficulty(self, session: InterviewSession) -> str:
        """Determine next question difficulty based on performance."""
        
        if not session.responses:
            return DifficultyLevel.INTERMEDIATE.value
        
        # Calculate average score from recent responses
        recent_scores = []
        for response in session.responses[-3:]:  # Last 3 responses
            if "evaluation" in response and "overall_score" in response["evaluation"]:
                recent_scores.append(response["evaluation"]["overall_score"])
        
        if not recent_scores:
            return DifficultyLevel.INTERMEDIATE.value
        
        avg_score = sum(recent_scores) / len(recent_scores)
        
        if avg_score >= 8:
            return DifficultyLevel.ADVANCED.value
        elif avg_score >= 6:
            return DifficultyLevel.INTERMEDIATE.value
        else:
            return DifficultyLevel.BEGINNER.value
    
    def _select_category(self, session: InterviewSession) -> str:
        """Select next question category based on coverage."""
        
        if not session.questions_asked:
            return QuestionCategory.BASIC_OPERATIONS.value
        
        # Simple round-robin for now
        categories = [
            QuestionCategory.BASIC_OPERATIONS.value,
            QuestionCategory.FORMULAS_FUNCTIONS.value,
            QuestionCategory.DATA_ANALYSIS.value,
            QuestionCategory.ADVANCED_FEATURES.value,
            QuestionCategory.SCENARIO_BASED.value
        ]
        
        return categories[len(session.questions_asked) % len(categories)]
    
    def _calculate_final_score(self, responses: List[Dict]) -> float:
        """Calculate final interview score."""
        
        if not responses:
            return 0.0
        
        scores = []
        for response in responses:
            if "evaluation" in response and "overall_score" in response["evaluation"]:
                scores.append(response["evaluation"]["overall_score"])
        
        if not scores:
            return 0.0
        
        return sum(scores) / len(scores) * 10  # Convert to 0-100 scale
