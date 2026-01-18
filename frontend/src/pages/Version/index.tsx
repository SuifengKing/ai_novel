import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';
import { Loading } from '@/components/common/Loading';
import { VersionList, type Version } from '@/components/features/version/VersionList';
import { ContentViewer } from '@/components/features/version/ContentViewer';
import { DiffViewer } from '@/components/features/version/DiffViewer';
import { RestoreButton } from '@/components/features/version/RestoreButton';
import toast from '@/utils/toast';

/**
 * 历史版本页面
 */
export default function Version() {
  const { projectId } = useParams<{ projectId: string }>();
  const [versions, setVersions] = useState<Version[]>([]);
  const [selectedVersion, setSelectedVersion] = useState<Version | null>(null);
  const [compareVersion, setCompareVersion] = useState<Version | null>(null);
  const [viewMode, setViewMode] = useState<'list' | 'content' | 'compare'>('list');
  const [isLoading, setIsLoading] = useState(true);
  const [isRestoring, setIsRestoring] = useState(false);

  // 模拟加载版本数据
  useEffect(() => {
    const mockVersions: Version[] = [
      {
        id: 1,
        version: 1,
        created_at: '2026-01-18T10:00:00Z',
        created_by: '张三',
        note: '初始版本',
        content: '这是第一章的初始内容...',
      },
      {
        id: 2,
        version: 2,
        created_at: '2026-01-18T14:30:00Z',
        created_by: '张三',
        note: '添加了角色介绍',
        content: '这是第一章的初始内容...\n\n角色介绍：\n林凡是一个普通的山村少年...',
      },
      {
        id: 3,
        version: 3,
        created_at: '2026-01-18T18:00:00Z',
        created_by: '张三',
        note: '完善了世界观设定',
        content: '这是第一章的初始内容...\n\n角色介绍：\n林凡是一个普通的山村少年...\n\n世界观：\n这是一个修仙世界...',
      },
    ];
    
    setVersions(mockVersions);
    setIsLoading(false);
  }, [projectId]);

  const handleVersionSelect = (version: Version) => {
    setSelectedVersion(version);
    setViewMode('content');
  };

  const handleVersionRestore = async (versionId: number) => {
    setIsRestoring(true);
    try {
      // TODO: 调用API恢复版本
      await new Promise(resolve => setTimeout(resolve, 1000));
      toast.success('版本恢复成功');
    } catch {
      toast.error('版本恢复失败');
    } finally {
      setIsRestoring(false);
    }
  };

  const handleCompare = () => {
    if (selectedVersion && compareVersion) {
      setViewMode('compare');
    }
  };

  const handleBack = () => {
    setViewMode('list');
    setSelectedVersion(null);
    setCompareVersion(null);
  };

  if (isLoading) {
    return (
      <div className='h-full flex items-center justify-center'>
        <Loading />
      </div>
    );
  }

  return (
    <div className='h-full flex flex-col p-6'>
      <h1 className='text-2xl font-bold text-gray-900 dark:text-white mb-6'>
        历史版本
      </h1>

      {viewMode === 'list' && (
        <div className='flex gap-6 flex-1 overflow-auto'>
          {/* 版本列表 */}
          <div className='w-96'>
            <VersionList
              versions={versions}
              currentVersionId={versions[versions.length - 1]?.id || 0}
              onVersionSelect={handleVersionSelect}
              onVersionRestore={handleVersionRestore}
            />
          </div>

          {/* 说明信息 */}
          <div className='flex-1'>
            <Card className='h-full flex items-center justify-center'>
              <div className='text-center'>
                <div className='text-6xl mb-4'>??</div>
                <h3 className='text-xl font-semibold text-gray-900 dark:text-white mb-2'>
                  版本历史管理
                </h3>
                <p className='text-gray-600 dark:text-gray-400 mb-6'>
                  查看和恢复历史版本，对比不同版本之间的差异
                </p>
                <div className='space-y-2 text-sm text-gray-500 dark:text-gray-400'>
                  <p>?? 查看版本内容</p>
                  <p>?? 对比版本差异</p>
                  <p>?? 恢复历史版本</p>
                  <p>?? 版本统计信息</p>
                </div>
              </div>
            </Card>
          </div>
        </div>
      )}

      {viewMode === 'content' && selectedVersion && (
        <div className='flex gap-6 flex-1 overflow-auto'>
          {/* 版本列表 */}
          <div className='w-96'>
            <VersionList
              versions={versions}
              currentVersionId={versions[versions.length - 1]?.id || 0}
              onVersionSelect={handleVersionSelect}
              onVersionRestore={handleVersionRestore}
            />
          </div>

          {/* 内容查看 */}
          <div className='flex-1 flex flex-col gap-4'>
            <div className='flex items-center gap-2'>
              <Button variant='text' onClick={handleBack}>
                ← 返回
              </Button>
            </div>
            
            <ContentViewer version={selectedVersion} />
            
            <RestoreButton
              onRestore={() => handleVersionRestore(selectedVersion.id)}
              isRestoring={isRestoring}
              disabled={selectedVersion.id === versions[versions.length - 1]?.id}
            />
          </div>
        </div>
      )}

      {viewMode === 'compare' && selectedVersion && compareVersion && (
        <div className='flex gap-6 flex-1 overflow-auto'>
          {/* 版本列表 */}
          <div className='w-96'>
            <VersionList
              versions={versions}
              currentVersionId={versions[versions.length - 1]?.id || 0}
              onVersionSelect={handleVersionSelect}
              onVersionRestore={handleVersionRestore}
            />
          </div>

          {/* 对比视图 */}
          <div className='flex-1 flex flex-col gap-4'>
            <div className='flex items-center justify-between'>
              <div className='flex items-center gap-2'>
                <Button variant='text' onClick={handleBack}>
                  ← 返回
                </Button>
                <span className='text-sm text-gray-600 dark:text-gray-400'>
                  对比: v{selectedVersion.version} vs v{compareVersion.version}
                </span>
              </div>
            </div>
            
            <DiffViewer version1={selectedVersion} version2={compareVersion} />
          </div>
        </div>
      )}
    </div>
  );
}
