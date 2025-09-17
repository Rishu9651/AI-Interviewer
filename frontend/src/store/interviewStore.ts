import { create } from 'zustand';
import { InterviewState, InterviewSession, Question, InterviewResponse, EvaluationMetrics } from '../types';

interface InterviewStore extends InterviewState {
  // Actions
  setSession: (session: InterviewSession) => void;
  setCurrentQuestion: (question: Question | null) => void;
  addResponse: (response: InterviewResponse) => void;
  addEvaluation: (evaluation: EvaluationMetrics) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  setPhase: (phase: 'setup' | 'interview' | 'completed') => void;
  reset: () => void;
}

const initialState: InterviewState = {
  session: null,
  currentQuestion: null,
  responses: [],
  evaluations: [],
  isLoading: false,
  error: null,
  phase: 'setup',
};

export const useInterviewStore = create<InterviewStore>((set) => ({
  ...initialState,
  
  setSession: (session) => set({ session }),
  
  setCurrentQuestion: (question) => set({ currentQuestion: question }),
  
  addResponse: (response) => set((state) => ({
    responses: [...state.responses, response]
  })),
  
  addEvaluation: (evaluation) => set((state) => ({
    evaluations: [...state.evaluations, evaluation]
  })),
  
  setLoading: (loading) => set({ isLoading: loading }),
  
  setError: (error) => set({ error }),
  
  setPhase: (phase) => set({ phase }),
  
  reset: () => set(initialState),
}));
