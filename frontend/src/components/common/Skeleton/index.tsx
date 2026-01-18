import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * Skeleton组件属性
 */
interface SkeletonProps {
  className?: string;
  width?: string | number;
  height?: string | number;
  variant?: 'text' | 'circular' | 'rectangular';
}

/**
 * Skeleton组件
 *
 * @param className - 自定义类名
 * @param width - 宽度
 * @param height - 高度
 * @param variant - 变体：文本、圆形、矩形
 */
export const Skeleton: React.FC<SkeletonProps> = ({
  className,
  width,
  height,
  variant = 'text',
}) => {
  const baseStyles = cn(
    'animate-pulse',
    'bg-gray-200',
    'rounded',
    variant === 'circular' && 'rounded-full',
    variant === 'rectangular' && 'rounded-md',
    variant === 'text' && 'rounded-sm',
    className
  );

  const style: React.CSSProperties = {
    width: width || (variant === 'text' ? '100%' : undefined),
    height: height || (variant === 'text' ? '1rem' : undefined),
  };

  return <div className={baseStyles} style={style} aria-hidden="true" />;
};

/**
 * 卡片Skeleton组件
 */
export const CardSkeleton: React.FC = () => {
  return (
    <div className="border border-gray-200 rounded-lg p-4 space-y-3">
      <Skeleton variant="rectangular" height={160} />
      <Skeleton variant="text" width="70%" />
      <Skeleton variant="text" width="50%" />
      <Skeleton variant="text" width="40%" />
    </div>
  );
};

/**
 * 列表Skeleton组件
 */
export const ListSkeleton: React.FC<{ count?: number }> = ({ count = 5 }) => {
  return (
    <div className="space-y-3">
      {Array.from({ length: count }).map((_, i) => (
        <div key={i} className="flex items-center gap-3">
          <Skeleton variant="circular" width={40} height={40} />
          <div className="flex-1 space-y-2">
            <Skeleton variant="text" width="60%" />
            <Skeleton variant="text" width="40%" />
          </div>
        </div>
      ))}
    </div>
  );
};

export default Skeleton;