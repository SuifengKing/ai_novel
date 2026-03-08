import React from 'react';
import { Clock, User, FileText } from 'lucide-react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';
import { formatDate } from '@/utils/format';

export interface Version {
  id: number;
  version: number;
  created_at: string;
  created_by: string;
  note?: string;
  content: string;
}

interface VersionListProps {
  versions: Version[];
  currentVersionId: number;
  onVersionSelect: (version: Version) => void;
  onVersionRestore?: (versionId: number) => void;
}

export const VersionList: React.FC<VersionListProps> = ({
  versions,
  currentVersionId,
  onVersionSelect,
  onVersionRestore,
}) => {
  return (
    <div className='h-full flex flex-col'>
      <div className='mb-4'>
        <h2 className='text-lg font-semibold text-gray-900 dark:text-white mb-2'>
          版本历史
        </h2>
        <p className='text-sm text-gray-600 dark:text-gray-400'>
          共 {versions.length} 个版本
        </p>
      </div>

      <div className='flex-1 overflow-auto space-y-2'>
        {versions.map((version, index) => (
          <VersionItem
            key={version.id}
            version={version}
            index={index}
            isCurrent={version.id === currentVersionId}
            onSelect={() => onVersionSelect(version)}
            onRestore={() => onVersionRestore?.(version.id)}
          />
        ))}
      </div>
    </div>
  );
};

interface VersionItemProps {
  version: Version;
  index: number;
  isCurrent: boolean;
  onSelect: () => void;
  onRestore: () => void;
}

const VersionItem: React.FC<VersionItemProps> = ({
  version,
  index,
  isCurrent,
  onSelect,
  onRestore,
}) => {
  return (
    <Card
      className={`p-4 cursor-pointer transition-all hover:shadow-md ${isCurrent ? 'ring-2 ring-blue-500' : ''}`}
      onClick={onSelect}
    >
      <div className='flex items-start justify-between'>
        <div className='flex-1'>
          <div className='flex items-center gap-2 mb-2'>
            <span className='text-2xl font-bold text-blue-600 dark:text-blue-400'>
              v{version.version}
            </span>
            {isCurrent && (
              <span className='px-2 py-1 text-xs bg-blue-500 text-white rounded'>
                当前版本
              </span>
            )}
          </div>

          <div className='space-y-1 text-sm text-gray-600 dark:text-gray-400'>
            <div className='flex items-center gap-2'>
              <Clock className='w-4 h-4' />
              <span>{formatDate(version.created_at)}</span>
            </div>
            <div className='flex items-center gap-2'>
              <User className='w-4 h-4' />
              <span>{version.created_by}</span>
            </div>
            <div className='flex items-center gap-2'>
              <FileText className='w-4 h-4' />
              <span>{version.content.length} 字符</span>
            </div>
          </div>

          {version.note && (
            <p className='mt-2 text-sm text-gray-500 dark:text-gray-400 italic'>
              "{version.note}"
            </p>
          )}
        </div>

        {!isCurrent && (
          <Button
            variant='secondary'
            size='sm'
            onClick={(e) => {
              e.stopPropagation();
              onRestore();
            }}
          >
            恢复
          </Button>
        )}
      </div>
    </Card>
  );
};

export default VersionList;
