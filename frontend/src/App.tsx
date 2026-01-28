import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ToastContainer } from './components/common/Toast';
import Home from './pages/Home';
import Settings from './pages/Settings';
import AIChat from './pages/AIChat';
import ProjectLayout from './pages/Project';
import BasicInfo from './pages/Project/BasicInfo';
import Worldview from './pages/Project/Worldview';
import Character from './pages/Project/Character';
import Scene from './pages/Project/Scene';
import Outline from './pages/Project/Outline';
import DetailedOutline from './pages/Project/DetailedOutline';
import Chapter from './pages/Project/Chapter';
import ProjectAIChat from './pages/Project/AIChat';
import Inspiration from './pages/Project/Inspiration';
import AIGenerator from './pages/Project/AIGenerator';
import AIPolish from './pages/Project/AIPolish';
import ProjectSettings from './pages/Project/Settings';

/**
 * 应用根组件
 */
function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        {/* Toast通知容器 */}
        <ToastContainer />

        {/* 路由配置 */}
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/settings" element={<Settings />} />
          <Route path="/ai/chat" element={<AIChat />} />
          <Route path="/project/:projectId/*" element={<ProjectLayout />}>
            <Route index element={<Navigate to="basic-info" replace />} />
            <Route path="basic-info" element={<BasicInfo />} />
            <Route path="worldview" element={<Worldview />} />
            <Route path="character" element={<Character />} />
            <Route path="scene" element={<Scene />} />
            <Route path="outline" element={<Outline />} />
            <Route path="detailed-outline" element={<DetailedOutline />} />
            <Route path="chapter" element={<Chapter />} />
            <Route path="ai-chat" element={<ProjectAIChat />} />
            <Route path="inspiration" element={<Inspiration />} />
            <Route path="ai-generator" element={<AIGenerator />} />
            <Route path="ai-polish" element={<AIPolish />} />
            <Route path="settings" element={<ProjectSettings />} />
          </Route>
        </Routes>
      </div>
    </Router>
  );
}

export default App;