import React from 'react';
import { useUIStore } from '@/stores/uiStore';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import { CheckCircle, XCircle, AlertCircle, Info, X } from 'lucide-react';

/**
 * Toast消息类型
 */
export type ToastType = 'success' | 'error' | 'warning' | 'info';

/**
 * Toast消息接口
 */
export interface ToastMessage {
  id: string;
  type: ToastType;
  message: string;
}

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * Toast样式配置
 */
const toastStyles: Record<ToastType, { bg: string; icon: React.ComponentType<{ className?: string }>; iconColor: string; textColor: string }> = {
  success: {
    bg: 'bg-success-50',
    icon: CheckCircle,
    iconColor: 'text-success-600',
    textColor: 'text-gray-900',
  },
  error: {
    bg: 'bg-error-50',
    icon: XCircle,
    iconColor: 'text-error-600',
    textColor: 'text-gray-900',
  },
  warning: {
    bg: 'bg-warning-50',
    icon: AlertCircle,
    iconColor: 'text-warning-600',
    textColor: 'text-gray-900',
  },
  info: {
    bg: 'bg-info-50',
    icon: Info,
    iconColor: 'text-info-600',
    textColor: 'text-gray-900',
  },
};

/**
 * Toast组件
 */
export const Toast: React.FC<{ toast: ToastMessage }> = ({ toast }) => {
  const { removeToast } = useUIStore();
  const { bg, icon: Icon, iconColor, textColor } = toastStyles[toast.type];

  return (
    <div
      className={cn(
        'flex items-center gap-3',
        'px-4 py-3',
        'rounded-lg',
        'shadow-lg',
        'shadow-gray-500/50',
        'border',
        'border-gray-200',
        'bg-white',
        'animate-slide-in-right',
        'min-w-[300px]',
        'max-w-md',
        bg
      )}
    >
      <Icon className={cn('w-5 h-5 flex-shrink-0', iconColor)} />
      <span className={cn('flex-1 text-sm font-semibold', textColor)}>{toast.message}</span>
      <button
        onClick={() => removeToast(toast.id)}
        className={cn('hover:opacity-75 transition-opacity flex-shrink-0', textColor)}
      >
        <X className="w-4 h-4" />
      </button>
    </div>
  );
};

/**
 * Toast容器组件
 */
export const ToastContainer: React.FC = () => {
  const { toasts } = useUIStore();

  return (
    <div className="fixed top-4 right-4 z-[9999] flex flex-col gap-2 pointer-events-none">
      {toasts.map((toast) => (
        <div key={toast.id} className="pointer-events-auto">
          <Toast toast={toast} />
        </div>
      ))}
    </div>
  );
};

export default ToastContainer;