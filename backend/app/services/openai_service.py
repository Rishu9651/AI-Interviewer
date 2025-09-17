"""OpenAI service for question generation and evaluation."""

import json
from typing import Dict, List, Optional, Tuple
import openai
from ..core.config import settings

# Initialize OpenAI client
openai.api_key = settings.openai_api_key


class OpenAIService:
    """Service for OpenAI API interactions."""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=settings.openai_api_key)
    
    async def generate_question(
        self, 
        category: str, 
        difficulty: str, 
        previous_questions: List[str] = None
    ) -> Dict:
        """Generate a new Excel interview question."""
        
        prompt = f"""
        You are an expert Excel interviewer. Generate a {difficulty} level question for the {category} category.
        
        Previous questions asked: {previous_questions or []}
        
        Requirements:
        1. Create a realistic, business-relevant Excel scenario
        2. Make it appropriate for {difficulty} level
        3. Include specific Excel functions or features to test
        4. Provide clear evaluation criteria
        
        Return your response as JSON with these fields:
        - question_text: The actual question
        - expected_keywords: List of key Excel terms/functions
        - evaluation_criteria: Dict with criteria and descriptions
        - follow_up_questions: List of potential follow-up questions
        - sample_answers: List of good sample answers
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert Excel interviewer and technical assessor."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content
            return json.loads(content)
            
        except Exception as e:
            print(f"Error generating question: {e}")
            return self._get_fallback_question(category, difficulty)
    
    async def evaluate_response(
        self, 
        question: str, 
        response: str, 
        expected_keywords: List[str],
        evaluation_criteria: Dict[str, str]
    ) -> Dict:
        """Evaluate a candidate's response to an Excel question."""
        
        prompt = f"""
        You are an expert Excel interviewer evaluating a candidate's response.
        
        Question: {question}
        Candidate Response: {response}
        Expected Keywords: {expected_keywords}
        Evaluation Criteria: {evaluation_criteria}
        
        Evaluate the response on these dimensions (0-10 scale):
        1. Technical Accuracy: How correct is the technical approach?
        2. Problem-solving Approach: How well did they break down the problem?
        3. Efficiency & Best Practices: Did they suggest efficient methods?
        4. Communication Clarity: How clear was their explanation?
        
        Provide specific feedback for each dimension and an overall score.
        
        Return as JSON:
        - technical_accuracy: score (0-10)
        - problem_solving_approach: score (0-10)
        - efficiency_best_practices: score (0-10)
        - communication_clarity: score (0-10)
        - overall_score: weighted average
        - feedback: detailed feedback for each dimension
        - strengths: list of strengths
        - areas_for_improvement: list of improvement areas
        """
        
        try:
            response_obj = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert Excel interviewer providing detailed, constructive feedback."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=800
            )
            
            content = response_obj.choices[0].message.content
            return json.loads(content)
            
        except Exception as e:
            print(f"Error evaluating response: {e}")
            return self._get_fallback_evaluation()
    
    async def generate_feedback_report(
        self, 
        session_data: Dict,
        evaluation_history: List[Dict]
    ) -> Dict:
        """Generate comprehensive feedback report."""
        
        prompt = f"""
        You are an expert Excel interviewer creating a comprehensive feedback report.
        
        Interview Session Data: {session_data}
        Evaluation History: {evaluation_history}
        
        Create a professional feedback report with:
        1. Overall performance summary
        2. Strengths demonstrated
        3. Areas for improvement
        4. Specific recommendations
        5. Next steps for development
        
        Be constructive, specific, and actionable.
        
        Return as JSON:
        - overall_score: final score (0-100)
        - strengths: list of key strengths
        - areas_for_improvement: list of improvement areas
        - detailed_evaluation: breakdown by category
        - recommendation: hiring recommendation with rationale
        - next_steps: specific development recommendations
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are an expert Excel interviewer creating comprehensive, constructive feedback reports."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1200
            )
            
            content = response.choices[0].message.content
            return json.loads(content)
            
        except Exception as e:
            print(f"Error generating feedback report: {e}")
            return self._get_fallback_feedback()
    
    def _get_fallback_question(self, category: str, difficulty: str) -> Dict:
        """Fallback question if OpenAI fails."""
        return {
            "question_text": f"Describe how you would use Excel to {category.replace('_', ' ')} in a business context.",
            "expected_keywords": ["excel", "data", "analysis"],
            "evaluation_criteria": {
                "technical_accuracy": "Correctness of Excel concepts",
                "problem_solving": "Logical approach to problem"
            },
            "follow_up_questions": ["Can you provide more detail?"],
            "sample_answers": ["I would use Excel functions to analyze the data..."]
        }
    
    def _get_fallback_evaluation(self) -> Dict:
        """Fallback evaluation if OpenAI fails."""
        return {
            "technical_accuracy": 5.0,
            "problem_solving_approach": 5.0,
            "efficiency_best_practices": 5.0,
            "communication_clarity": 5.0,
            "overall_score": 5.0,
            "feedback": "Response received, evaluation in progress.",
            "strengths": ["Participated in interview"],
            "areas_for_improvement": ["Provide more specific examples"]
        }
    
    def _get_fallback_feedback(self) -> Dict:
        """Fallback feedback if OpenAI fails."""
        return {
            "overall_score": 50.0,
            "strengths": ["Completed the interview"],
            "areas_for_improvement": ["Technical depth", "Specific examples"],
            "detailed_evaluation": {
                "technical_accuracy": 50.0,
                "problem_solving_approach": 50.0,
                "efficiency_best_practices": 50.0,
                "communication_clarity": 50.0
            },
            "recommendation": "Further evaluation recommended",
            "next_steps": ["Practice with Excel functions", "Study data analysis techniques"]
        }
