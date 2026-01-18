import { useUIStore } from '@/stores/uiStore';

/**
 * Toast辅助函数
 */
export const toast = {
  success: (message: string) => {
    useUIStore.getState().addToast({ type: 'success', message });
  },
  error: (message: string) => {
    useUIStore.getState().addToast({ type: 'error', message });
  },
  warning: (message: string) => {
    useUIStore.getState().addToast({ type: 'warning', message });
  },
  info: (message: string) => {
    useUIStore.getState().addToast({ type: 'info', message });
  },
};

export default toast;