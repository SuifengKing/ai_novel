import React from 'react';
import { Card } from '@/components/common/Card';
import type { Version } from '@/components/features/version/VersionList';

interface ContentViewerProps {
  version: Version | null;
}

export const ContentViewer: React.FC<ContentViewerProps> = ({ version }) => {
  if (!version) {
    return (
      <Card className='h-full flex items-center justify-center'>
        <div className='text-center text-gray-500 dark:text-gray-400'>
          <div className='text-6xl mb-4'>??</div>
          <p>ѡ��һ���汾�鿴����</p>
        </div>
      </Card>
    );
  }

  return (
    <div className='h-full flex flex-col'>
      <div className='mb-4'>
        <h2 className='text-lg font-semibold text-gray-900 dark:text-white mb-2'>
          �汾 v{version.version}
        </h2>
        <p className='text-sm text-gray-600 dark:text-gray-400'>
          {version.created_at} �� {version.created_by}
        </p>
        {version.note && (
          <p className='text-sm text-gray-500 dark:text-gray-400 mt-1 italic'>
            "{version.note}"
          </p>
        )}
      </div>

      <Card className='flex-1 overflow-auto p-4'>
        <div className='whitespace-pre-wrap text-gray-900 dark:text-white leading-relaxed'>
          {version.content}
        </div>
      </Card>
    </div>
  );
};

export default ContentViewer;
