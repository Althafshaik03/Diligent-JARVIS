import React, { useState, useEffect } from 'react';
import { ChatBox } from './components/ChatBox';
import { KnowledgePanel } from './components/KnowledgePanel';
import { StatusIndicator } from './components/StatusIndicator';
import { chatAPI, Message } from './api/client';
import './index.css';

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [status, setStatus] = useState<'connected' | 'disconnected' | 'warning'>('disconnected');
  const [statusMessage, setStatusMessage] = useState('Connecting...');

  // Check health on mount
  useEffect(() => {
    checkHealth();
    const interval = setInterval(checkHealth, 10000); // Check every 10 seconds
    return () => clearInterval(interval);
  }, []);

  const checkHealth = async () => {
    try {
      const health = await chatAPI.checkHealth();
      if (health.llm_service === 'running') {
        setStatus('connected');
        setStatusMessage('Jarvis Ready');
      } else {
        setStatus('warning');
        setStatusMessage('Ollama Not Running');
      }
    } catch {
      setStatus('disconnected');
      setStatusMessage('Backend Error');
    }
  };

  const handleSendMessage = async (userMessage: string) => {
    // Add user message
    const updatedMessages = [...messages, { role: 'user' as const, content: userMessage }];
    setMessages(updatedMessages);
    setIsLoading(true);

    try {
      const response = await chatAPI.sendMessage({
        query: userMessage,
        conversation_history: updatedMessages,
      });

      // Update messages with assistant response
      setMessages(response.conversation_history);
    } catch (error) {
      const errorMessage = `Error: ${(error as Error).message}`;
      setMessages([...updatedMessages, { role: 'assistant', content: errorMessage }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="h-screen flex flex-col bg-white">
      {/* Header */}
      <header className="bg-gradient-to-r from-blue-600 to-blue-700 text-white shadow-lg">
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold">🤖 Jarvis</h1>
            <p className="text-blue-100 text-sm">Personal AI Assistant</p>
          </div>
          <div className="flex items-center gap-4">
            <StatusIndicator status={status} message={statusMessage} />
            <KnowledgePanel onKnowledgeAdded={checkHealth} />
          </div>
        </div>
      </header>

      {/* Main Chat Area */}
      <main className="flex-1 overflow-hidden max-w-6xl mx-auto w-full">
        <ChatBox messages={messages} isLoading={isLoading} onSendMessage={handleSendMessage} />
      </main>

      {/* Footer */}
      <footer className="bg-gray-50 border-t border-gray-200 py-3 px-6 text-center text-sm text-gray-600">
        <p>Powered by LLaMA • Vector Database: Chroma</p>
      </footer>
    </div>
  );
}

export default App;
