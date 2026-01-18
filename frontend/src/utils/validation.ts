/**
 * 验证规则类型
 */
export interface ValidationRule {
  required?: boolean;
  minLength?: number;
  maxLength?: number;
  pattern?: RegExp;
  custom?: (value: string) => boolean | string;
}

/**
 * 验证结果类型
 */
export interface ValidationResult {
  isValid: boolean;
  error?: string;
}

/**
 * 验证文本
 *
 * @param value - 待验证的值
 * @param rules - 验证规则
 * @returns 验证结果
 */
export function validateText(value: string, rules: ValidationRule): ValidationResult {
  // 必填验证
  if (rules.required && !value.trim()) {
    return { isValid: false, error: '此项为必填项' };
  }

  // 最小长度验证
  if (rules.minLength && value.length < rules.minLength) {
    return { isValid: false, error: `最少需要${rules.minLength}个字符` };
  }

  // 最大长度验证
  if (rules.maxLength && value.length > rules.maxLength) {
    return { isValid: false, error: `最多允许${rules.maxLength}个字符` };
  }

  // 正则表达式验证
  if (rules.pattern && !rules.pattern.test(value)) {
    return { isValid: false, error: '格式不正确' };
  }

  // 自定义验证
  if (rules.custom) {
    const result = rules.custom(value);
    if (typeof result === 'string') {
      return { isValid: false, error: result };
    }
    if (!result) {
      return { isValid: false, error: '验证失败' };
    }
  }

  return { isValid: true };
}

/**
 * 验证邮箱
 *
 * @param email - 邮箱地址
 * @returns 是否有效
 */
export function isValidEmail(email: string): boolean {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

/**
 * 验证URL
 *
 * @param url - URL地址
 * @returns 是否有效
 */
export function isValidUrl(url: string): boolean {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
}

/**
 * 验证手机号（中国大陆）
 *
 * @param phone - 手机号
 * @returns 是否有效
 */
export function isValidPhone(phone: string): boolean {
  const phoneRegex = /^1[3-9]\d{9}$/;
  return phoneRegex.test(phone);
}

/**
 * 验证数字
 *
 * @param value - 待验证的值
 * @param min - 最小值
 * @param max - 最大值
 * @returns 是否有效
 */
export function isValidNumber(value: string, min?: number, max?: number): boolean {
  const num = parseFloat(value);
  if (isNaN(num)) return false;
  if (min !== undefined && num < min) return false;
  if (max !== undefined && num > max) return false;
  return true;
}

/**
 * 验证密码强度
 *
 * @param password - 密码
 * @returns 密码强度（0-4）
 */
export function getPasswordStrength(password: string): number {
  let strength = 0;

  // 长度检查
  if (password.length >= 8) strength++;
  if (password.length >= 12) strength++;

  // 包含数字
  if (/\d/.test(password)) strength++;

  // 包含小写字母
  if (/[a-z]/.test(password)) strength++;

  // 包含大写字母
  if (/[A-Z]/.test(password)) strength++;

  // 包含特殊字符
  if (/[!@#$%^&*(),.?":{}|<>]/.test(password)) strength++;

  return Math.min(strength, 4);
}

export default {
  validateText,
  isValidEmail,
  isValidUrl,
  isValidPhone,
  isValidNumber,
  getPasswordStrength,
};