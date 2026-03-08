/**
 * 菜单项类型
 */
export interface MenuItem {
  id: string;
  label: string;
  icon: React.ReactNode;
  path: string;
}

// 导出所有类型
export * from './project';
export * from './worldview';
export * from './character';
export * from './scene';
export * from './outline';
export * from './chapter';
export * from './ai';
export * from './roleTemplate';