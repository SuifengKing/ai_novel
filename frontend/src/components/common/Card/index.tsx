import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

/**
 * 卡片组件属性
 */
interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  children: React.ReactNode;
  hoverable?: boolean;
  clickable?: boolean;
  onClick?: () => void;
}

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * 卡片组件
 *
 * @param children - 卡片内容
 * @param hoverable - 是否可悬停
 * @param clickable - 是否可点击
 * @param onClick - 点击事件
 * @param className - 自定义类名
 * @param props - 其他div属性
 */
export const Card: React.FC<CardProps> = ({
  children,
  hoverable = false,
  clickable = false,
  onClick,
  className,
  ...props
}) => {
  const baseStyles = cn(
    'bg-white',
    'border border-gray-200',
    'rounded-lg',
    'shadow-sm',
    'transition-all duration-200',
    hoverable && 'hover:shadow-md',
    clickable && 'cursor-pointer hover:border-primary',
    className
  );

  return (
    <div className={baseStyles} onClick={onClick} {...props}>
      {children}
    </div>
  );
};

/**
 * 卡片头部组件
 */
export const CardHeader: React.FC<{ children: React.ReactNode; className?: string }> = ({
  children,
  className,
}) => {
  return (
    <div className={cn('px-6 py-4 border-b border-gray-200', className)}>
      {children}
    </div>
  );
};

/**
 * 卡片内容组件
 */
export const CardContent: React.FC<{ children: React.ReactNode; className?: string }> = ({
  children,
  className,
}) => {
  return <div className={cn('px-6 py-4', className)}>{children}</div>;
};

/**
 * 卡片底部组件
 */
export const CardFooter: React.FC<{ children: React.ReactNode; className?: string }> = ({
  children,
  className,
}) => {
  return (
    <div className={cn('px-6 py-4 border-t border-gray-200', className)}>
      {children}
    </div>
  );
};

/**
 * 卡片标题组件
 */
export const CardTitle: React.FC<{ children: React.ReactNode; className?: string }> = ({
  children,
  className,
}) => {
  return (
    <h3 className={cn('text-lg font-semibold text-gray-900', className)}>
      {children}
    </h3>
  );
};

export default Card;