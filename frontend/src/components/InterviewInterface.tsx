import React, { useState, useEffect } from 'react';
import { useInterviewStore } from '../store/interviewStore';
import { interviewAPI } from '../utils/api';
import { EvaluationMetrics } from '../types';

const InterviewInterface: React.FC = () => {
  const [currentResponse, setCurrentResponse] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [showEvaluation, setShowEvaluation] = useState(false);
  const [currentEvaluation, setCurrentEvaluation] = useState<EvaluationMetrics | null>(null);
  
  const {
    session,
    currentQuestion,
    responses,
    isLoading,
    error,
    setCurrentQuestion,
    addResponse,
    addEvaluation,
    setLoading,
    setError,
    setPhase,
  } = useInterviewStore();

  useEffect(() => {
    if (session && !currentQuestion) {
      loadNextQuestion();
    }
  }, [session, currentQuestion]);

  const loadNextQuestion = async () => {
    if (!session) return;

    setLoading(true);
    setError(null);

    try {
      const questionData = await interviewAPI.getNextQuestion(session.session_id);
      
      if (questionData.message === "No more questions available. Interview can be completed.") {
        // Interview is ready for completion
        setPhase('completed');
        return;
      }

      setCurrentQuestion(questionData);
      setShowEvaluation(false);
      setCurrentResponse('');
    } catch (error: any) {
      setError(error.response?.data?.detail || 'Failed to load next question');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmitResponse = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!currentResponse.trim() || !currentQuestion || !session) {
      return;
    }

    setIsSubmitting(true);
    setError(null);

    try {
      const responseData = await interviewAPI.submitResponse(session.session_id, {
        response_text: currentResponse.trim(),
        question_id: currentQuestion.question_id,
        timestamp: new Date().toISOString(),
      });

      // Add response to store
      addResponse({
        response_text: currentResponse.trim(),
        question_id: currentQuestion.question_id,
        timestamp: new Date().toISOString(),
      });

      // Add evaluation to store
      if (responseData.evaluation) {
        addEvaluation(responseData.evaluation);
        setCurrentEvaluation(responseData.evaluation);
        setShowEvaluation(true);
      }

      // Clear current response
      setCurrentResponse('');
      setCurrentQuestion(null);

      // Auto-load next question after a delay
      setTimeout(() => {
        loadNextQuestion();
      }, 3000);

    } catch (error: any) {
      setError(error.response?.data?.detail || 'Failed to submit response');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleCompleteInterview = async () => {
    if (!session) return;

    setLoading(true);
    setError(null);

    try {
      await interviewAPI.completeInterview(session.session_id);
      setPhase('completed');
    } catch (error: any) {
      setError(error.response?.data?.detail || 'Failed to complete interview');
    } finally {
      setLoading(false);
    }
  };

  if (isLoading && !currentQuestion) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading next question...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="card max-w-md">
          <div className="text-center">
            <div className="mx-auto flex items-center justify-center h-12 w-12 rounded-full bg-red-100">
              <svg className="h-6 w-6 text-red-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <h3 className="mt-2 text-sm font-medium text-gray-900">Error</h3>
            <p className="mt-1 text-sm text-gray-500">{error}</p>
            <div className="mt-6">
              <button
                onClick={() => window.location.reload()}
                className="btn-primary"
              >
                Try Again
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Excel Mock Interview</h1>
              <p className="text-sm text-gray-600">
                Welcome, {session?.candidate_name} • Question {responses.length + 1} of 8
              </p>
            </div>
            <div className="text-right">
              <div className="text-sm text-gray-500">Progress</div>
              <div className="w-32 bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                  style={{ width: `${((responses.length) / 8) * 100}%` }}
                ></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {showEvaluation && currentEvaluation && (
          <div className="mb-8">
            <div className="card bg-green-50 border-green-200">
              <div className="flex items-start">
                <div className="flex-shrink-0">
                  <svg className="h-5 w-5 text-green-400" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                  </svg>
                </div>
                <div className="ml-3">
                  <h3 className="text-sm font-medium text-green-800">Response Evaluated</h3>
                  <div className="mt-2 text-sm text-green-700">
                    <p><strong>Overall Score:</strong> {currentEvaluation.overall_score.toFixed(1)}/10</p>
                    <p className="mt-1">{currentEvaluation.feedback}</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {currentQuestion && (
          <div className="space-y-6">
            {/* Question */}
            <div className="card">
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0">
                  <div className="flex items-center justify-center h-8 w-8 rounded-full bg-primary-100">
                    <span className="text-sm font-medium text-primary-600">Q</span>
                  </div>
                </div>
                <div className="flex-1">
                  <h3 className="text-lg font-medium text-gray-900 mb-2">
                    {currentQuestion.category.replace('_', ' ').toUpperCase()} • {currentQuestion.difficulty.toUpperCase()}
                  </h3>
                  <p className="text-gray-700 leading-relaxed">
                    {currentQuestion.question_text}
                  </p>
                </div>
              </div>
            </div>

            {/* Response Form */}
            <div className="card">
              <form onSubmit={handleSubmitResponse} className="space-y-4">
                <div>
                  <label htmlFor="response" className="block text-sm font-medium text-gray-700 mb-2">
                    Your Response
                  </label>
                  <textarea
                    id="response"
                    name="response"
                    rows={6}
                    value={currentResponse}
                    onChange={(e) => setCurrentResponse(e.target.value)}
                    className="input-field resize-none"
                    placeholder="Please provide your detailed response here..."
                    disabled={isSubmitting}
                  />
                </div>
                
                <div className="flex justify-end">
                  <button
                    type="submit"
                    disabled={!currentResponse.trim() || isSubmitting}
                    className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    {isSubmitting ? (
                      <div className="flex items-center">
                        <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                        </svg>
                        Submitting...
                      </div>
                    ) : (
                      'Submit Response'
                    )}
                  </button>
                </div>
              </form>
            </div>
          </div>
        )}

        {/* Complete Interview Button */}
        {responses.length >= 5 && (
          <div className="mt-8 text-center">
            <button
              onClick={handleCompleteInterview}
              disabled={isLoading}
              className="btn-primary bg-green-600 hover:bg-green-700"
            >
              {isLoading ? 'Completing Interview...' : 'Complete Interview'}
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default InterviewInterface;
