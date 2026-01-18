import React from 'react';

/**
 * Footer组件
 */
export const Footer: React.FC = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="fixed bottom-0 left-0 right-0 h-12 bg-white border-t border-gray-200 z-30">
      <div className="h-full px-4 flex items-center justify-between">
        {/* 左侧：版权信息 */}
        <div className="text-sm text-gray-600">
          © {currentYear} AI小说创作工具. All rights reserved.
        </div>

        {/* 右侧：版本信息 */}
        <div className="text-sm text-gray-500">
          v1.0.0
        </div>
      </div>
    </footer>
  );
};

export default Footer;