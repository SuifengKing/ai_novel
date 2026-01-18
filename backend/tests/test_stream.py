"""
流式输出测试
"""

import pytest
from fastapi.testclient import TestClient


class TestStreamOutput:
    """流式输出测试类"""

    def test_chapter_generator_stream(self, client: TestClient):
        """
        测试章节生成器的流式输出

        Args:
            client: 测试客户端

        Note:
            测试流式输出功能，验证内容可以实时返回
        """
        # 创建AI配置
        config_data = {
            "provider_name": "iFlow",
            "api_url": "https://apis.iflow.cn/v1",
            "api_key": "sk-9fa3d9052dd14978c90c63c7dd954c26",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        # 创建项目
        project_data = {
            "name": "修仙测试项目",
            "theme": "修仙世界",
            "genre": "玄幻",
            "description": "一个关于修仙的故事"
        }
        project_response = client.post("/api/v1/projects", json=project_data)
        project_id = project_response.json()["data"]["id"]

        # 创建细纲
        detailed_outline_data = {
            "chapter_number": 1,
            "content": "第一章：少年林凡\n\n林凡是一个山村少年，拥有罕见的修炼天赋。"
        }
        detailed_outline_response = client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)
        detailed_outline_id = detailed_outline_response.json()["data"]["id"]

        # 调用流式章节生成器
        request_data = {
            "api_config_id": config_id,
            "project_id": project_id,
            "detailed_outline_id": detailed_outline_id,
            "context_chapter_count": 0,
            "model_name": "glm-4.6"
        }
        response = client.post("/api/v1/ai/chapter-generator-stream", json=request_data)

        print(f"\n=== 流式章节生成器测试 ===")
        print(f"响应状态码: {response.status_code}")

        # 验证响应
        assert response.status_code == 200
        assert response.headers["content-type"] == "text/plain; charset=utf-8"

        # 读取流式内容
        content = response.content.decode('utf-8')
        
        print(f"生成内容长度: {len(content)} 字符")
        print(f"生成内容预览: {content[:200]}...")
        
        # 验证内容不为空
        assert len(content) > 0
        assert "第" in content or "章" in content  # 确保包含章节相关内容

        print("\n✅ 流式输出测试通过")