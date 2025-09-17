import axios from 'axios';

const API_BASE_URL = (import.meta as any).env.VITE_API_BASE_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

export interface CreateSessionRequest {
  candidate_name: string;
  candidate_email?: string;
}

export interface SubmitResponseRequest {
  response_text: string;
  question_id: string;
  timestamp: string;
}

export const interviewAPI = {
  // Create a new interview session
  createSession: async (data: CreateSessionRequest) => {
    const response = await api.post('/api/v1/interview/sessions', data);
    return response.data;
  },

  // Start an interview
  startInterview: async (sessionId: string) => {
    const response = await api.post(`/api/v1/interview/sessions/${sessionId}/start`);
    return response.data;
  },

  // Get next question
  getNextQuestion: async (sessionId: string) => {
    const response = await api.get(`/api/v1/interview/sessions/${sessionId}/next-question`);
    return response.data;
  },

  // Submit response
  submitResponse: async (sessionId: string, data: SubmitResponseRequest) => {
    const response = await api.post(`/api/v1/interview/sessions/${sessionId}/responses`, data);
    return response.data;
  },

  // Complete interview
  completeInterview: async (sessionId: string) => {
    const response = await api.post(`/api/v1/interview/sessions/${sessionId}/complete`);
    return response.data;
  },

  // Get session status
  getSessionStatus: async (sessionId: string) => {
    const response = await api.get(`/api/v1/interview/sessions/${sessionId}/status`);
    return response.data;
  },

  // Get interview report
  getInterviewReport: async (sessionId: string) => {
    const response = await api.get(`/api/v1/interview/sessions/${sessionId}/report`);
    return response.data;
  },
};

export default api;
