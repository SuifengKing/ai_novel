"""
章节管理模块测试
测试章节的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestChapterAPI:
    """章节API测试类"""

    def test_create_chapter_success(self, client: TestClient, sample_project_data):
        """
        测试创建章节成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建章节
        chapter_data = {
            "outline_id": None,
            "detailed_outline_id": None,
            "chapter_number": 1,
            "title": "第一章：神秘玉佩",
            "content": "在一个偏远的山村中，少年林凡偶然发现了一块神秘的玉佩..."
        }
        response = client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)

        # 打印响应内容用于调试
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应状态码
        assert response.status_code == 201

        # 验证响应数据
        data = response.json()
        assert data["code"] == 201
        assert data["message"] == "创建成功"
        assert data["data"]["project_id"] == project_id
        assert data["data"]["chapter_number"] == chapter_data["chapter_number"]
        assert data["data"]["title"] == chapter_data["title"]
        assert data["data"]["content"] == chapter_data["content"]
        assert "id" in data["data"]

    def test_get_chapter_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取章节成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建章节
        chapter_data = {
            "outline_id": None,
            "detailed_outline_id": None,
            "chapter_number": 1,
            "title": "第一章：神秘玉佩",
            "content": "在一个偏远的山村中，少年林凡偶然发现了一块神秘的玉佩..."
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)
        chapter_id = create_response.json()["data"]["id"]

        # 获取章节
        response = client.get(f"/api/v1/chapters/{chapter_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == chapter_id
        assert data["data"]["title"] == chapter_data["title"]

    def test_get_chapter_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的章节

        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/chapters/99999")

        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data

    def test_update_chapter_success(self, client: TestClient, sample_project_data):
        """
        测试更新章节成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建章节
        chapter_data = {
            "outline_id": None,
            "detailed_outline_id": None,
            "chapter_number": 1,
            "title": "第一章：神秘玉佩",
            "content": "在一个偏远的山村中，少年林凡偶然发现了一块神秘的玉佩..."
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)
        chapter_id = create_response.json()["data"]["id"]

        # 更新章节
        update_data = {
            "outline_id": None,
            "detailed_outline_id": None,
            "chapter_number": 1,
            "title": "第一章：神秘玉佩（更新）",
            "content": "更新后的章节内容：在一个偏远的山村中，少年林凡偶然发现了一块神秘的玉佩，玉佩中蕴含着上古修仙者的传承..."
        }
        response = client.put(f"/api/v1/chapters/{chapter_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["title"] == update_data["title"]
        assert data["data"]["version"] == 2  # 版本应该递增

    def test_delete_chapter_success(self, client: TestClient, sample_project_data):
        """
        测试删除章节成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建章节
        chapter_data = {
            "outline_id": None,
            "detailed_outline_id": None,
            "chapter_number": 1,
            "title": "第一章：神秘玉佩",
            "content": "在一个偏远的山村中，少年林凡偶然发现了一块神秘的玉佩..."
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)
        chapter_id = create_response.json()["data"]["id"]

        # 删除章节
        response = client.delete(f"/api/v1/chapters/{chapter_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_chapters_list(self, client: TestClient, sample_project_data):
        """
        测试获取章节列表

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建多个章节
        for i in range(3):
            chapter_data = {
                "outline_id": None,
                "detailed_outline_id": None,
                "chapter_number": i + 1,
                "title": f"第{i+1}章：章节标题",
                "content": f"第{i+1}章的内容"
            }
            client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)

        # 获取章节列表
        response = client.get(f"/api/v1/projects/{project_id}/chapters")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_chapters_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取章节列表的分页功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建5个章节
        for i in range(5):
            chapter_data = {
                "outline_id": None,
                "detailed_outline_id": None,
                "chapter_number": i + 1,
                "title": f"第{i+1}章：章节标题",
                "content": f"第{i+1}章的内容"
            }
            client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)

        # 获取第一页（每页2个）
        response = client.get(f"/api/v1/projects/{project_id}/chapters?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_chapters_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取章节列表的排序功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建3个章节
        for i in range(3):
            chapter_data = {
                "outline_id": None,
                "detailed_outline_id": None,
                "chapter_number": i + 1,
                "title": f"第{i+1}章：章节标题",
                "content": f"第{i+1}章的内容"
            }
            client.post(f"/api/v1/projects/{project_id}/chapters", json=chapter_data)

        # 获取排序后的列表（按章节号升序，这是默认排序）
        response = client.get(f"/api/v1/projects/{project_id}/chapters?sort_by=chapter_number&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["chapter_number"] == 1
        assert items[1]["chapter_number"] == 2
        assert items[2]["chapter_number"] == 3