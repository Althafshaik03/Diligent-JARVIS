import React from 'react';

interface StatusIndicatorProps {
  status: 'connected' | 'disconnected' | 'warning';
  message: string;
}

export const StatusIndicator: React.FC<StatusIndicatorProps> = ({ status, message }) => {
  const statusColors = {
    connected: 'bg-green-500',
    disconnected: 'bg-red-500',
    warning: 'bg-yellow-500',
  };

  return (
    <div className="flex items-center gap-2 px-3 py-1 bg-gray-100 rounded-full text-sm">
      <div className={`w-2 h-2 rounded-full ${statusColors[status]} animate-pulse`}></div>
      <span className="text-gray-700">{message}</span>
    </div>
  );
};
