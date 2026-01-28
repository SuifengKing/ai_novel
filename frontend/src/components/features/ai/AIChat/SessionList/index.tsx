import React, { useState } from 'react';
import { MessageSquare, Trash2, Plus, Edit2, Check, X } from 'lucide-react';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import { formatDate } from '@/utils/format';
import type { ChatSession } from '@/types';

/**
 * 会话列表组件
 */
interface SessionListProps {
  sessions: ChatSession[];
  currentSessionId: number | null;
  onSelectSession: (sessionId: number) => void;
  onCreateSession: () => void;
  onDeleteSession: (sessionId: number) => void;
  onUpdateSession?: (sessionId: number, data: { session_name?: string }) => void;
}

/**
 * 会话列表组件
 */
interface SessionListProps {
  sessions: Session[];
  currentSessionId: number | null;
  onSelectSession: (sessionId: number) => void;
  onCreateSession: () => void;
  onDeleteSession: (sessionId: number) => void;
  onUpdateSession?: (sessionId: number, data: { session_name?: string }) => void;
}

export const SessionList: React.FC<SessionListProps> = ({
  sessions,
  currentSessionId,
  onSelectSession,
  onCreateSession,
  onDeleteSession,
  onUpdateSession,
}) => {
  const [editingSessionId, setEditingSessionId] = useState<number | null>(null);
  const [editingSessionName, setEditingSessionName] = useState('');

  const handleStartEdit = (session: ChatSession) => {
    setEditingSessionId(session.id);
    setEditingSessionName(session.session_name || `对话 #${session.id}`);
  };

  const handleSaveEdit = (sessionId: number) => {
    if (editingSessionName.trim()) {
      onUpdateSession?.(sessionId, { session_name: editingSessionName.trim() });
    }
    setEditingSessionId(null);
    setEditingSessionName('');
  };

  const handleCancelEdit = () => {
    setEditingSessionId(null);
    setEditingSessionName('');
  };
  return (
    <div className="flex flex-col h-full bg-white dark:bg-gray-900 border-r border-gray-200 dark:border-gray-700">
      {/* 头部 */}
      <div className="p-4 border-b border-gray-200 dark:border-gray-700">
        <Button onClick={onCreateSession} className="w-full" icon={<Plus className="w-5 h-5" />}>
          新建对话
        </Button>
      </div>

      {/* 会话列表 */}
      <div className="flex-1 overflow-auto">
        {sessions.length === 0 ? (
          <div className="p-4 text-center">
            <div className="text-4xl mb-2">💭</div>
            <p className="text-sm text-gray-500 dark:text-gray-400">暂无对话</p>
          </div>
        ) : (
          <div className="p-2 space-y-1">
            {sessions.map((session) => (
              <Card
                key={session.id}
                className={`p-3 cursor-pointer transition-all hover:bg-gray-50 dark:hover:bg-gray-800 ${
                  currentSessionId === session.id
                    ? 'bg-blue-50 dark:bg-blue-900 border-blue-200 dark:border-blue-700'
                    : ''
                }`}
                onClick={() => onSelectSession(session.id)}
              >
                <div className="flex items-start gap-3">
                  {/* 图标 */}
                  <div className="flex-shrink-0 mt-1">
                    <MessageSquare className="w-5 h-5 text-gray-400 dark:text-gray-500" />
                  </div>

                  {/* 内容 */}
                  <div className="flex-1 min-w-0">
                    {editingSessionId === session.id ? (
                      // 编辑模式
                      <div className="flex items-center gap-1">
                        <input
                          type="text"
                          className="flex-1 min-w-0 px-2 py-1 text-sm border border-blue-300 rounded focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
                          value={editingSessionName}
                          onChange={(e) => setEditingSessionName(e.target.value)}
                          onKeyDown={(e) => {
                            if (e.key === 'Enter') {
                              handleSaveEdit(session.id);
                            } else if (e.key === 'Escape') {
                              handleCancelEdit();
                            }
                          }}
                          autoFocus
                        />
                        <Button
                          variant="ghost"
                          size="sm"
                          title="保存"
                          onClick={(e) => {
                            e.stopPropagation();
                            handleSaveEdit(session.id);
                          }}
                          className="flex-shrink-0 text-green-500 hover:text-green-600 dark:text-green-400 dark:hover:text-green-300"
                        >
                          <Check className="w-4 h-4" />
                        </Button>
                        <Button
                          variant="ghost"
                          size="sm"
                          title="取消"
                          onClick={(e) => {
                            e.stopPropagation();
                            handleCancelEdit();
                          }}
                          className="flex-shrink-0 text-gray-400 hover:text-gray-500 dark:text-gray-500 dark:hover:text-gray-400"
                        >
                          <X className="w-4 h-4" />
                        </Button>
                      </div>
                    ) : (
                      // 显示模式
                      <>
                        <h4 className="font-medium text-gray-900 dark:text-white truncate">
                          {session.session_name || `对话 #${session.id}`}
                        </h4>
                        <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                          {formatDate(session.updated_at)}
                        </p>
                        {session.message_count !== undefined && (
                          <p className="text-xs text-gray-400 dark:text-gray-500 mt-1">
                            {session.message_count} 条消息
                          </p>
                        )}
                      </>
                    )}
                  </div>

                  {/* 操作按钮 */}
                  {editingSessionId !== session.id && (
                    <div className="flex gap-1">
                      <Button
                        variant="ghost"
                        size="sm"
                        title="重命名"
                        onClick={(e) => {
                          e.stopPropagation();
                          handleStartEdit(session);
                        }}
                        className="flex-shrink-0 text-gray-400 hover:text-blue-500 dark:text-gray-500 dark:hover:text-blue-400"
                      >
                        <Edit2 className="w-4 h-4" />
                      </Button>
                      <Button
                        variant="ghost"
                        size="sm"
                        title="删除对话"
                        onClick={(e) => {
                          e.stopPropagation();
                          onDeleteSession(session.id);
                        }}
                        className="flex-shrink-0 text-gray-400 hover:text-red-500 dark:text-gray-500 dark:hover:text-red-400"
                      >
                        <Trash2 className="w-4 h-4" />
                      </Button>
                    </div>
                  )}
                </div>
              </Card>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default SessionList;