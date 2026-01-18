import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

/**
 * 输入框大小类型
 */
type InputSize = 'sm' | 'md' | 'lg';

/**
 * 输入框组件属性
 */
interface InputProps extends Omit<React.InputHTMLAttributes<HTMLInputElement>, 'size'> {
  label?: string;
  error?: string;
  size?: InputSize;
  fullWidth?: boolean;
}

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * 输入框样式配置
 */
const sizeStyles: Record<InputSize, string> = {
  sm: 'px-3 py-1.5 text-sm',
  md: 'px-4 py-2 text-base',
  lg: 'px-6 py-3 text-lg',
};

/**
 * 输入框组件
 *
 * @param label - 标签文本
 * @param error - 错误信息
 * @param size - 输入框大小：小、中、大
 * @param fullWidth - 是否全宽
 * @param className - 自定义类名
 * @param props - 其他输入框属性
 */
export const Input: React.FC<InputProps> = ({
  label,
  error,
  size = 'md',
  fullWidth = false,
  className,
  disabled,
  ...props
}) => {
  const baseStyles = cn(
    'w-full',
    'border rounded-lg',
    'transition-colors duration-200',
    'focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent',
    'disabled:bg-gray-100 disabled:cursor-not-allowed',
    sizeStyles[size],
    error
      ? 'border-error focus:ring-error'
      : 'border-gray-300 focus:border-primary',
    fullWidth && 'w-full',
    disabled && 'bg-gray-100 cursor-not-allowed',
    className
  );

  return (
    <div className={fullWidth ? 'w-full' : ''}>
      {label && (
        <label className="block text-sm font-medium text-gray-700 mb-1">
          {label}
        </label>
      )}
      <input className={baseStyles} disabled={disabled} {...props} />
      {error && (
        <p className="mt-1 text-sm text-error">{error}</p>
      )}
    </div>
  );
};

export default Input;