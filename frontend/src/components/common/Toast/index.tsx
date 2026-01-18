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
const toastStyles: Record<ToastType, { bg: string; icon: React.ComponentType<{ className?: string }>; iconColor: string }> = {
  success: {
    bg: 'bg-success',
    icon: CheckCircle,
    iconColor: 'text-white',
  },
  error: {
    bg: 'bg-error',
    icon: XCircle,
    iconColor: 'text-white',
  },
  warning: {
    bg: 'bg-warning',
    icon: AlertCircle,
    iconColor: 'text-white',
  },
  info: {
    bg: 'bg-info',
    icon: Info,
    iconColor: 'text-white',
  },
};

/**
 * Toast组件
 */
export const Toast: React.FC<{ toast: ToastMessage }> = ({ toast }) => {
  const { removeToast } = useUIStore();
  const { bg, icon: Icon, iconColor } = toastStyles[toast.type];

  return (
    <div
      className={cn(
        'flex items-center gap-3',
        'px-4 py-3',
        'rounded-lg',
        'shadow-lg',
        'text-white',
        'animate-slide-in-right',
        bg
      )}
    >
      <Icon className={cn('w-5 h-5', iconColor)} />
      <span className="flex-1">{toast.message}</span>
      <button
        onClick={() => removeToast(toast.id)}
        className="hover:opacity-75 transition-opacity"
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
    <div className="fixed top-4 right-4 z-50 flex flex-col gap-2">
      {toasts.map((toast) => (
        <Toast key={toast.id} toast={toast} />
      ))}
    </div>
  );
};

export default ToastContainer;