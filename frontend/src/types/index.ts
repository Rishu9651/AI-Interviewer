export interface InterviewSession {
  session_id: string;
  candidate_name: string;
  candidate_email?: string;
  current_phase: string;
  status: string;
  questions_asked: string[];
  final_score?: number;
  feedback_report?: string;
  created_at: string;
  updated_at: string;
}

export interface Question {
  question_id: string;
  question_text: string;
  category: string;
  difficulty: string;
  phase: string;
}

export interface InterviewResponse {
  response_text: string;
  question_id: string;
  timestamp: string;
}

export interface EvaluationMetrics {
  technical_accuracy: number;
  problem_solving_approach: number;
  efficiency_best_practices: number;
  communication_clarity: number;
  overall_score: number;
  feedback: string;
  strengths: string[];
  areas_for_improvement: string[];
}

export interface FeedbackReport {
  overall_score: number;
  strengths: string[];
  areas_for_improvement: string[];
  detailed_evaluation: Record<string, number>;
  recommendation: string;
  next_steps: string[];
}

export interface InterviewState {
  session: InterviewSession | null;
  currentQuestion: Question | null;
  responses: InterviewResponse[];
  evaluations: EvaluationMetrics[];
  isLoading: boolean;
  error: string | null;
  phase: 'setup' | 'interview' | 'completed';
}
