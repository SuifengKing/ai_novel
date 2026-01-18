import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

/**
 * 按钮变体类型
 */
type ButtonVariant = 'primary' | 'secondary' | 'text' | 'danger' | 'ghost';

/**
 * 按钮大小类型
 */
type ButtonSize = 'sm' | 'md' | 'lg';

/**
 * 按钮组件属性
 */
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: ButtonVariant;
  size?: ButtonSize;
  fullWidth?: boolean;
  icon?: React.ReactNode;
  children?: React.ReactNode;
}

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * 按钮样式配置
 */
const buttonStyles: Record<ButtonVariant, string> = {
  primary: 'bg-blue-600 hover:bg-blue-700 text-white',
  secondary: 'bg-white hover:bg-gray-50 text-blue-600 border border-blue-600',
  text: 'bg-transparent hover:bg-gray-100 text-blue-600',
  danger: 'bg-red-600 hover:bg-red-700 text-white',
  ghost: 'bg-transparent hover:bg-gray-100 text-gray-700',
};

const sizeStyles: Record<ButtonSize, string> = {
  sm: 'px-3 py-1.5 text-sm',
  md: 'px-4 py-2 text-base',
  lg: 'px-6 py-3 text-lg',
};

/**
 * 按钮组件
 *
 * @param variant - 按钮变体：主要、次要、文本、危险、幽灵
 * @param size - 按钮大小：小、中、大
 * @param fullWidth - 是否全宽
 * @param icon - 图标
 * @param children - 按钮内容
 * @param className - 自定义类名
 * @param disabled - 是否禁用
 * @param props - 其他按钮属性
 */
export const Button: React.FC<ButtonProps> = ({
  variant = 'primary',
  size = 'md',
  fullWidth = false,
  icon,
  children,
  className,
  disabled,
  ...props
}) => {
  const baseStyles = cn(
    'inline-flex items-center justify-center gap-2',
    'font-medium rounded-lg',
    'transition-colors duration-200',
    'focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-600',
    'disabled:opacity-50 disabled:cursor-not-allowed',
    buttonStyles[variant],
    sizeStyles[size],
    fullWidth && 'w-full',
    disabled && 'opacity-50 cursor-not-allowed',
    className
  );

  return (
    <button className={baseStyles} disabled={disabled} {...props}>
      {icon}
      {children}
    </button>
  );
};

export default Button;