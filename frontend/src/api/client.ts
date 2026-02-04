import axios from 'axios';

export interface Message {
  role: 'user' | 'assistant';
  content: string;
}

export interface ChatRequest {
  query: string;
  conversation_history: Message[];
}

export interface ChatResponse {
  response: string;
  sources: string[];
  conversation_history: Message[];
}

export interface KnowledgeRequest {
  text: string;
  metadata?: Record<string, unknown>;
}

const API_BASE = '/api';

const apiClient = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const chatAPI = {
  sendMessage: async (request: ChatRequest): Promise<ChatResponse> => {
    const response = await apiClient.post<ChatResponse>('/chat/message', request);
    return response.data;
  },

  checkHealth: async () => {
    const response = await apiClient.get('/chat/health');
    return response.data;
  },
};

export const knowledgeAPI = {
  addKnowledge: async (request: KnowledgeRequest) => {
    const response = await apiClient.post('/knowledge/add', request);
    return response.data;
  },

  listKnowledge: async () => {
    const response = await apiClient.get('/knowledge/list');
    return response.data;
  },

  clearKnowledge: async () => {
    const response = await apiClient.delete('/knowledge/clear');
    return response.data;
  },
};
