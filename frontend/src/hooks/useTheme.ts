import { useEffect } from 'react';
import { useUIStore } from '@/stores/uiStore';

/**
 * 主题切换Hook
 *
 * @returns { theme, setTheme, toggleTheme }
 * @property theme - 当前主题（'light' | 'dark'）
 * @property setTheme - 设置主题
 * @property toggleTheme - 切换主题
 */
export function useTheme() {
  const { theme, setTheme } = useUIStore();

  // 应用主题到HTML元素
  useEffect(() => {
    const root = document.documentElement;
    if (theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }
  }, [theme]);

  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light');
  };

  return { theme, setTheme, toggleTheme };
}

export default useTheme;