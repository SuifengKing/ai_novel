import React from 'react';
import { PenTool, Edit3, FileCheck, ChevronDown } from 'lucide-react';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';

/**
 * 对话模板类型
 */
interface Template {
  id: number;
  name: string;
  description: string;
  icon: React.ReactNode;
}

/**
 * 对话模板选择器组件
 */
interface TemplateSelectorProps {
  templates?: Template[];
  selectedTemplateId?: number;
  onSelectTemplate: (templateId: number) => void;
}

const defaultTemplates: Template[] = [
  {
    id: 1,
    name: '作家',
    description: '以作家的身份提供创作建议',
    icon: <PenTool className="w-5 h-5" />,
  },
  {
    id: 2,
    name: '编辑',
    description: '以编辑的身份提供修改建议',
    icon: <Edit3 className="w-5 h-5" />,
  },
  {
    id: 3,
    name: '审稿人',
    description: '以审稿人的身份提供反馈',
    icon: <FileCheck className="w-5 h-5" />,
  },
];

export const TemplateSelector: React.FC<TemplateSelectorProps> = ({
  templates = defaultTemplates,
  selectedTemplateId,
  onSelectTemplate,
}) => {
  const [isOpen, setIsOpen] = React.useState(false);
  const selectedTemplate = templates.find((t) => t.id === selectedTemplateId);

  return (
    <div className="relative">
      {/* 当前选择的模板 */}
      <Button
        variant="ghost"
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center gap-2"
      >
        {selectedTemplate?.icon || <PenTool className="w-5 h-5" />}
        <span>{selectedTemplate?.name || '选择模板'}</span>
        <ChevronDown className={`w-4 h-4 transition-transform ${isOpen ? 'rotate-180' : ''}`} />
      </Button>

      {/* 模板下拉列表 */}
      {isOpen && (
        <Card className="absolute top-full left-0 mt-2 w-64 z-10 p-2">
          {templates.map((template) => (
            <button
              key={template.id}
              className={`w-full flex items-center gap-3 p-3 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors ${
                selectedTemplateId === template.id ? 'bg-blue-50 dark:bg-blue-900' : ''
              }`}
              onClick={() => {
                onSelectTemplate(template.id);
                setIsOpen(false);
              }}
            >
              <div className="text-gray-600 dark:text-gray-400">{template.icon}</div>
              <div className="flex-1 text-left">
                <div className="font-medium text-gray-900 dark:text-white">{template.name}</div>
                <div className="text-xs text-gray-500 dark:text-gray-400">{template.description}</div>
              </div>
            </button>
          ))}
        </Card>
      )}
    </div>
  );
};

export default TemplateSelector;