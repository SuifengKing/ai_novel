import { ToastContainer } from './components/common/Toast';

/**
 * 应用根组件
 */
function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Toast通知容器 */}
      <ToastContainer />

      {/* 主内容区域 */}
      <div className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">
          AI小说创作工具
        </h1>
        <p className="text-gray-600">
          欢迎使用AI小说创作工具！项目正在开发中...
        </p>
      </div>
    </div>
  );
}

export default App;
