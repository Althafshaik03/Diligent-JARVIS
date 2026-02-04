import React, { useState } from 'react';
import { knowledgeAPI } from '../api/client';

interface KnowledgePanelProps {
  onKnowledgeAdded: () => void;
}

export const KnowledgePanel: React.FC<KnowledgePanelProps> = ({ onKnowledgeAdded }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [knowledgeText, setKnowledgeText] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleAddKnowledge = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!knowledgeText.trim()) return;

    setIsSubmitting(true);
    try {
      await knowledgeAPI.addKnowledge({
        text: knowledgeText,
        metadata: { added_at: new Date().toISOString() },
      });
      setKnowledgeText('');
      onKnowledgeAdded();
      alert('Knowledge added successfully!');
    } catch (error) {
      alert('Error adding knowledge: ' + (error as Error).message);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="relative">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors"
      >
        📚 Knowledge
      </button>

      {isOpen && (
        <div className="absolute right-0 mt-2 w-80 bg-white rounded-lg shadow-xl border border-gray-200 p-4 z-50">
          <h3 className="font-bold text-lg mb-3">Add Knowledge</h3>
          <form onSubmit={handleAddKnowledge}>
            <textarea
              value={knowledgeText}
              onChange={(e) => setKnowledgeText(e.target.value)}
              placeholder="Paste knowledge, documents, or instructions here..."
              className="w-full h-32 p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-500 resize-none"
            />
            <button
              type="submit"
              disabled={isSubmitting || !knowledgeText.trim()}
              className="w-full mt-3 px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:bg-gray-400 transition-colors"
            >
              {isSubmitting ? 'Adding...' : 'Add Knowledge'}
            </button>
          </form>
          <button
            onClick={() => setIsOpen(false)}
            className="w-full mt-2 px-4 py-2 text-gray-600 hover:text-gray-800"
          >
            Close
          </button>
        </div>
      )}
    </div>
  );
};
