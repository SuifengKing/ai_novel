import React, { useState } from 'react';
import ReactDiffViewer, { DiffMethod } from 'react-diff-viewer-continued';
import { Card } from '@/components/common/Card';
import { Button } from '@/components/common/Button';
import type { Version } from '@/components/features/version/VersionList';

interface DiffViewerProps {
  version1: Version | null;
  version2: Version | null;
}

export const DiffViewer: React.FC<DiffViewerProps> = ({ version1, version2 }) => {
  const [splitView, setSplitView] = useState(true);

  if (!version1 || !version2) {
    return (
      <Card className='h-full flex items-center justify-center'>
        <div className='text-center text-gray-500 dark:text-gray-400'>
          <div className='text-6xl mb-4'>📝</div>
          <p>选择两个版本进行对比</p>
        </div>
      </Card>
    );
  }

  return (
    <div className='h-full flex flex-col'>
      <div className='flex items-center justify-between mb-4'>
        <div>
          <h2 className='text-lg font-semibold text-gray-900 dark:text-white'>
            版本对比
          </h2>
          <p className='text-sm text-gray-600 dark:text-gray-400'>
            v{version1.version} vs v{version2.version}
          </p>
        </div>
        <Button
          variant='ghost'
          size='sm'
          onClick={() => setSplitView(!splitView)}
        >
          {splitView ? '合并' : '拆分'}
        </Button>
      </div>

      <Card className='flex-1 overflow-auto'>
        <ReactDiffViewer
          oldValue={version1.content}
          newValue={version2.content}
          splitView={splitView}
          useDarkTheme={document.documentElement.classList.contains('dark')}
          compareMethod={DiffMethod.WORDS}
          leftTitle={`v${version1.version}`}
          rightTitle={`v${version2.version}`}
        />
      </Card>
    </div>
  );
};

export default DiffViewer;
