import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';

/**
 * Toast消息接口
 */
export interface Toast {
  id: string;
  type: 'success' | 'error' | 'warning' | 'info';
  message: string;
  duration?: number;
}

/**
 * UI状态接口
 */
interface UIState {
  // 主题
  theme: 'light' | 'dark';
  setTheme: (theme: 'light' | 'dark') => void;

  // 侧边栏
  sidebarCollapsed: boolean;
  toggleSidebar: () => void;

  // AI面板
  aiPanelCollapsed: boolean;
  toggleAIPanel: () => void;

  // Toast通知
  toasts: Toast[];
  addToast: (toast: Omit<Toast, 'id'>) => void;
  removeToast: (id: string) => void;

  // 模态框
  modals: Record<string, boolean>;
  openModal: (key: string) => void;
  closeModal: (key: string) => void;
}

/**
 * UI Store
 */
export const useUIStore = create<UIState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        theme: 'light',
        sidebarCollapsed: false,
        aiPanelCollapsed: false,
        toasts: [],
        modals: {},

        // 设置主题
        setTheme: (theme) => {
          set({ theme });
          document.documentElement.classList.toggle('dark', theme === 'dark');
        },

        // 切换侧边栏
        toggleSidebar: () => {
          set({ sidebarCollapsed: !get().sidebarCollapsed });
        },

        // 切换AI面板
        toggleAIPanel: () => {
          set({ aiPanelCollapsed: !get().aiPanelCollapsed });
        },

        // 添加Toast
        addToast: (toast) => {
          const id = Date.now().toString();
          set({ toasts: [...get().toasts, { ...toast, id }] });

          // 自动移除
          setTimeout(() => {
            get().removeToast(id);
          }, toast.duration || 3000);
        },

        // 移除Toast
        removeToast: (id) => {
          set({ toasts: get().toasts.filter((t) => t.id !== id) });
        },

        // 打开模态框
        openModal: (key) => {
          set({ modals: { ...get().modals, [key]: true } });
        },

        // 关闭模态框
        closeModal: (key) => {
          set({ modals: { ...get().modals, [key]: false } });
        },
      }),
      {
        name: 'ui-storage',
        partialize: (state) => ({
          theme: state.theme,
          sidebarCollapsed: state.sidebarCollapsed,
        }),
      }
    ),
    { name: 'UIStore' }
  )
);