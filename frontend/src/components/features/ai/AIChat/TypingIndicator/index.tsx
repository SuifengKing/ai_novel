import React from 'react';

/**
 * 打字动画组件
 */
export const TypingIndicator: React.FC = () => {
  return (
    <div className="flex mb-4 justify-start">
      <div className="bg-gray-200 dark:bg-gray-700 rounded-lg p-4">
        <div className="flex space-x-2">
          <div className="w-2 h-2 bg-gray-500 dark:bg-gray-400 rounded-full animate-bounce" />
          <div
            className="w-2 h-2 bg-gray-500 dark:bg-gray-400 rounded-full animate-bounce"
            style={{ animationDelay: '0.1s' }}
          />
          <div
            className="w-2 h-2 bg-gray-500 dark:bg-gray-400 rounded-full animate-bounce"
            style={{ animationDelay: '0.2s' }}
          />
        </div>
      </div>
    </div>
  );
};

export default TypingIndicator;