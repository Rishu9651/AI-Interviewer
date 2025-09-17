import React, { useState } from 'react';
import { useInterviewStore } from '../store/interviewStore';
import { interviewAPI } from '../utils/api';

const InterviewSetup: React.FC = () => {
  const [candidateName, setCandidateName] = useState('');
  const [candidateEmail, setCandidateEmail] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  
  const { setSession, setPhase, setError } = useInterviewStore();

  const handleStartInterview = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!candidateName.trim()) {
      setError('Please enter your name');
      return;
    }

    setIsLoading(true);
    setError(null);

    try {
      // Create session
      const sessionData = await interviewAPI.createSession({
        candidate_name: candidateName.trim(),
        candidate_email: candidateEmail.trim() || undefined,
      });

      // Start interview
      const startData = await interviewAPI.startInterview(sessionData.session_id);

      // Update store
      setSession({
        session_id: sessionData.session_id,
        candidate_name: candidateName.trim(),
        candidate_email: candidateEmail.trim() || undefined,
        current_phase: startData.phase,
        status: 'active',
        questions_asked: [],
        created_at: new Date().toISOString(),
        updated_at: new Date().toISOString(),
      });

      setPhase('interview');
    } catch (error: any) {
      setError(error.response?.data?.detail || 'Failed to start interview');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <div>
          <div className="mx-auto h-12 w-12 flex items-center justify-center rounded-full bg-primary-100">
            <svg className="h-6 w-6 text-primary-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
          </div>
          <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
            Excel Mock Interview
          </h2>
          <p className="mt-2 text-center text-sm text-gray-600">
            Welcome! Let's assess your Excel skills with our AI-powered interviewer.
          </p>
        </div>
        
        <form className="mt-8 space-y-6" onSubmit={handleStartInterview}>
          <div className="space-y-4">
            <div>
              <label htmlFor="candidateName" className="block text-sm font-medium text-gray-700">
                Full Name *
              </label>
              <input
                id="candidateName"
                name="candidateName"
                type="text"
                required
                value={candidateName}
                onChange={(e) => setCandidateName(e.target.value)}
                className="input-field mt-1"
                placeholder="Enter your full name"
              />
            </div>
            
            <div>
              <label htmlFor="candidateEmail" className="block text-sm font-medium text-gray-700">
                Email Address (Optional)
              </label>
              <input
                id="candidateEmail"
                name="candidateEmail"
                type="email"
                value={candidateEmail}
                onChange={(e) => setCandidateEmail(e.target.value)}
                className="input-field mt-1"
                placeholder="Enter your email address"
              />
            </div>
          </div>

          <div>
            <button
              type="submit"
              disabled={isLoading}
              className="group relative w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-lg text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isLoading ? (
                <div className="flex items-center">
                  <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Starting Interview...
                </div>
              ) : (
                'Start Interview'
              )}
            </button>
          </div>
        </form>
        
        <div className="mt-6">
          <div className="relative">
            <div className="absolute inset-0 flex items-center">
              <div className="w-full border-t border-gray-300" />
            </div>
            <div className="relative flex justify-center text-sm">
              <span className="px-2 bg-gray-50 text-gray-500">What to expect</span>
            </div>
          </div>
          
          <div className="mt-6 space-y-3 text-sm text-gray-600">
            <div className="flex items-start">
              <svg className="h-5 w-5 text-green-500 mt-0.5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
              </svg>
              <span>5-8 questions covering different Excel skill levels</span>
            </div>
            <div className="flex items-start">
              <svg className="h-5 w-5 text-green-500 mt-0.5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
              </svg>
              <span>Real-time evaluation and feedback</span>
            </div>
            <div className="flex items-start">
              <svg className="h-5 w-5 text-green-500 mt-0.5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
              </svg>
              <span>Comprehensive performance report at the end</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default InterviewSetup;
