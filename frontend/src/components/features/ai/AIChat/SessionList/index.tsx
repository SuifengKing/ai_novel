import React from 'react';
import { MessageSquare, Trash2, Plus } from 'lucide-react';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import { formatDate } from '@/utils/format';

/**
 * 会话列表项接口
 */
interface Session {
  id: number;
  name: string;
  created_at: string;
  updated_at: string;
  message_count?: number;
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
}

export const SessionList: React.FC<SessionListProps> = ({
  sessions,
  currentSessionId,
  onSelectSession,
  onCreateSession,
  onDeleteSession,
}) => {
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
                    <h4 className="font-medium text-gray-900 dark:text-white truncate">
                      {session.name || `对话 #${session.id}`}
                    </h4>
                    <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                      {formatDate(session.updated_at)}
                    </p>
                    {session.message_count !== undefined && (
                      <p className="text-xs text-gray-400 dark:text-gray-500 mt-1">
                        {session.message_count} 条消息
                      </p>
                    )}
                  </div>

                  {/* 删除按钮 */}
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
              </Card>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default SessionList;