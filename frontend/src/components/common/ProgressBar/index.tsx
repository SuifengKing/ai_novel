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
 * ProgressBar组件属性
 */
interface ProgressBarProps {
  value: number;
  max?: number;
  label?: string;
  showPercentage?: boolean;
  color?: 'blue' | 'green' | 'yellow' | 'red' | 'purple';
  size?: 'sm' | 'md' | 'lg';
  className?: string;
}

/**
 * 颜色配置
 */
const colorStyles: Record<string, string> = {
  blue: 'bg-blue-600',
  green: 'bg-green-600',
  yellow: 'bg-yellow-600',
  red: 'bg-red-600',
  purple: 'bg-purple-600',
};

/**
 * 尺寸配置
 */
const sizeStyles: Record<string, { bar: string; text: string }> = {
  sm: { bar: 'h-1', text: 'text-xs' },
  md: { bar: 'h-2.5', text: 'text-sm' },
  lg: { bar: 'h-4', text: 'text-base' },
};

/**
 * ProgressBar组件
 *
 * @param value - 进度值（0-100）
 * @param max - 最大值
 * @param label - 标签
 * @param showPercentage - 是否显示百分比
 * @param color - 颜色
 * @param size - 尺寸
 * @param className - 自定义类名
 */
export const ProgressBar: React.FC<ProgressBarProps> = ({
  value,
  max = 100,
  label,
  showPercentage = false,
  color = 'blue',
  size = 'md',
  className,
}) => {
  // 计算百分比
  const percentage = Math.min(Math.max((value / max) * 100, 0), 100);

  return (
    <div className={cn('w-full', className)}>
      {/* 标签和百分比 */}
      {(label || showPercentage) && (
        <div className="flex items-center justify-between mb-1">
          {label && (
            <span className={cn('text-gray-700 font-medium', sizeStyles[size].text)}>
              {label}
            </span>
          )}
          {showPercentage && (
            <span className={cn('text-gray-600', sizeStyles[size].text)}>
              {Math.round(percentage)}%
            </span>
          )}
        </div>
      )}

      {/* 进度条 */}
      <div className="w-full bg-gray-200 rounded-full overflow-hidden">
        <div
          className={cn(
            'transition-all duration-300 ease-out',
            colorStyles[color],
            sizeStyles[size].bar
          )}
          style={{ width: `${percentage}%` }}
          role="progressbar"
          aria-valuenow={value}
          aria-valuemin={0}
          aria-valuemax={max}
          aria-label={label}
        />
      </div>
    </div>
  );
};

/**
 * 分段进度条组件
 */
interface SegmentedProgressBarProps {
  segments: Array<{ value: number; color?: string; label?: string }>;
  className?: string;
}

export const SegmentedProgressBar: React.FC<SegmentedProgressBarProps> = ({
  segments,
  className,
}) => {
  const total = segments.reduce((sum, seg) => sum + seg.value, 0);

  return (
    <div className={cn('w-full bg-gray-200 rounded-full overflow-hidden flex', className)}>
      {segments.map((segment, index) => {
        const percentage = (segment.value / total) * 100;
        return (
          <div
            key={index}
            className={cn(
              'transition-all duration-300 ease-out h-2.5',
              colorStyles[segment.color || 'blue']
            )}
            style={{ width: `${percentage}%` }}
            title={segment.label}
          />
        );
      })}
    </div>
  );
};

export default ProgressBar;