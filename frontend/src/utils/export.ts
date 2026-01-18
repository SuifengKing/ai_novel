/**
 * 导出为Markdown
 *
 * @param data - 数据对象
 * @returns Markdown字符串
 */
export function exportToMarkdown(data: Record<string, unknown>): string {
  let markdown = '';

  for (const [key, value] of Object.entries(data)) {
    if (value !== null && value !== undefined) {
      // 处理嵌套对象
      if (typeof value === 'object' && !Array.isArray(value)) {
        markdown += `## ${key}\n\n`;
        markdown += exportToMarkdown(value as Record<string, unknown>);
        markdown += '\n';
      }
      // 处理数组
      else if (Array.isArray(value)) {
        markdown += `## ${key}\n\n`;
        value.forEach((item, index) => {
          markdown += `${index + 1}. ${item}\n`;
        });
        markdown += '\n';
      }
      // 处理字符串
      else {
        markdown += `## ${key}\n\n${value}\n\n`;
      }
    }
  }

  return markdown;
}

/**
 * 导出为JSON
 *
 * @param data - 数据对象
 * @param pretty - 是否格式化，默认true
 * @returns JSON字符串
 */
export function exportToJson(data: unknown, pretty: boolean = true): string {
  return pretty ? JSON.stringify(data, null, 2) : JSON.stringify(data);
}

/**
 * 下载文件
 *
 * @param content - 文件内容
 * @param filename - 文件名
 * @param mimeType - MIME类型
 */
export function downloadFile(content: string, filename: string, mimeType: string = 'text/plain'): void {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}

/**
 * 导出为Markdown文件
 *
 * @param data - 数据对象
 * @param filename - 文件名
 */
export function exportMarkdownFile(data: Record<string, unknown>, filename: string): void {
  const markdown = exportToMarkdown(data);
  downloadFile(markdown, `${filename}.md`, 'text/markdown');
}

/**
 * 导出为JSON文件
 *
 * @param data - 数据对象
 * @param filename - 文件名
 */
export function exportJsonFile(data: unknown, filename: string): void {
  const json = exportToJson(data);
  downloadFile(json, `${filename}.json`, 'application/json');
}

/**
 * 复制到剪贴板
 *
 * @param text - 要复制的文本
 * @returns Promise<boolean>
 */
export async function copyToClipboard(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch (err) {
    console.error('复制失败:', err);
    return false;
  }
}

export default {
  exportToMarkdown,
  exportToJson,
  downloadFile,
  exportMarkdownFile,
  exportJsonFile,
  copyToClipboard,
};