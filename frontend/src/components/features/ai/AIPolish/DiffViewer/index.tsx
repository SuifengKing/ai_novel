import React from 'react';
import ReactDiffViewer, { DiffMethod } from 'react-diff-viewer-continued';

interface DiffViewerProps {
  original: string;
  modified: string;
  splitView?: boolean;
}

export const DiffViewer: React.FC<DiffViewerProps> = ({
  original,
  modified,
  splitView = true,
}) => {
  return (
    <div className='w-full h-full'>
      <ReactDiffViewer
        oldValue={original}
        newValue={modified}
        splitView={splitView}
        useDarkTheme={document.documentElement.classList.contains('dark')}
        compareMethod={DiffMethod.WORDS}
        leftTitle='原文'
        rightTitle='润色后'
      />
    </div>
  );
};

export default DiffViewer;
