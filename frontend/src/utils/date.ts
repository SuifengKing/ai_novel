import dayjs from 'dayjs';
import relativeTime from 'dayjs/plugin/relativeTime';
import 'dayjs/locale/zh-cn';

// 扩展dayjs插件
dayjs.extend(relativeTime);
dayjs.locale('zh-cn');

/**
 * 格式化日期
 *
 * @param date - 日期字符串或Date对象
 * @param format - 格式字符串，默认 'YYYY-MM-DD HH:mm:ss'
 * @returns 格式化后的日期字符串
 */
export function formatDate(date: string | Date, format: string = 'YYYY-MM-DD HH:mm:ss'): string {
  return dayjs(date).format(format);
}

/**
 * 格式化为相对时间（如：3分钟前）
 *
 * @param date - 日期字符串或Date对象
 * @returns 相对时间字符串
 */
export function formatRelativeTime(date: string | Date): string {
  return dayjs(date).fromNow();
}

/**
 * 格式化为简短日期（如：2024-01-18）
 *
 * @param date - 日期字符串或Date对象
 * @returns 简短日期字符串
 */
export function formatShortDate(date: string | Date): string {
  return dayjs(date).format('YYYY-MM-DD');
}

/**
 * 格式化为简短时间（如：14:30）
 *
 * @param date - 日期字符串或Date对象
 * @returns 简短时间字符串
 */
export function formatShortTime(date: string | Date): string {
  return dayjs(date).format('HH:mm');
}

/**
 * 获取当前时间戳
 *
 * @returns 当前时间戳（毫秒）
 */
export function getCurrentTimestamp(): number {
  return dayjs().valueOf();
}

/**
 * 判断是否为今天
 *
 * @param date - 日期字符串或Date对象
 * @returns 是否为今天
 */
export function isToday(date: string | Date): boolean {
  return dayjs(date).isSame(dayjs(), 'day');
}

/**
 * 判断是否为昨天
 *
 * @param date - 日期字符串或Date对象
 * @returns 是否为昨天
 */
export function isYesterday(date: string | Date): boolean {
  return dayjs(date).isSame(dayjs().subtract(1, 'day'), 'day');
}

export default {
  formatDate,
  formatRelativeTime,
  formatShortDate,
  formatShortTime,
  getCurrentTimestamp,
  isToday,
  isYesterday,
};