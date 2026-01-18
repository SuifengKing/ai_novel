import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

/**
 * 加载组件大小类型
 */
type LoadingSize = 'sm' | 'md' | 'lg';

/**
 * 加载组件属性
 */
interface LoadingProps {
  size?: LoadingSize;
  color?: string;
  className?: string;
}

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * 加载组件样式配置
 */
const sizeStyles: Record<LoadingSize, string> = {
  sm: 'w-4 h-4 border-2',
  md: 'w-8 h-8 border-3',
  lg: 'w-12 h-12 border-4',
};

/**
 * 加载组件
 *
 * @param size - 加载组件大小：小、中、大
 * @param color - 加载颜色
 * @param className - 自定义类名
 */
export const Loading: React.FC<LoadingProps> = ({
  size = 'md',
  color = 'border-primary',
  className,
}) => {
  return (
    <div
      className={cn(
        'inline-block',
        'rounded-full',
        'border-solid',
        'border-t-transparent',
        'animate-spin',
        sizeStyles[size],
        color,
        className
      )}
      role="status"
      aria-label="加载中"
    >
      <span className="sr-only">加载中</span>
    </div>
  );
};

/**
 * 页面加载组件
 */
export const PageLoading: React.FC<{ message?: string }> = ({ message = '加载中...' }) => {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen">
      <Loading size="lg" />
      <p className="mt-4 text-gray-600">{message}</p>
    </div>
  );
};

export default Loading;