"""
细纲管理模块测试
测试细纲的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestDetailedOutlineAPI:
    """细纲API测试类"""

    def test_create_detailed_outline_success(self, client: TestClient, sample_project_data):
        """
        测试创建细纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建细纲
        detailed_outline_data = {
            "outline_id": None,
            "chapter_number": 1,
            "content": "第一章细纲：主角林凡在山村中发现了一块神秘的玉佩，从此开启了他的修仙之路"
        }
        response = client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)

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
        assert data["data"]["chapter_number"] == detailed_outline_data["chapter_number"]
        assert data["data"]["content"] == detailed_outline_data["content"]
        assert "id" in data["data"]

    def test_get_detailed_outline_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取细纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建细纲
        detailed_outline_data = {
            "outline_id": None,
            "chapter_number": 1,
            "content": "第一章细纲：主角林凡在山村中发现了一块神秘的玉佩，从此开启了他的修仙之路"
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)
        detailed_outline_id = create_response.json()["data"]["id"]

        # 获取细纲
        response = client.get(f"/api/v1/detailed-outlines/{detailed_outline_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == detailed_outline_id
        assert data["data"]["chapter_number"] == detailed_outline_data["chapter_number"]

    def test_get_detailed_outline_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的细纲

        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/detailed-outlines/99999")

        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data

    def test_update_detailed_outline_success(self, client: TestClient, sample_project_data):
        """
        测试更新细纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建细纲
        detailed_outline_data = {
            "outline_id": None,
            "chapter_number": 1,
            "content": "第一章细纲：主角林凡在山村中发现了一块神秘的玉佩，从此开启了他的修仙之路"
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)
        detailed_outline_id = create_response.json()["data"]["id"]

        # 更新细纲
        update_data = {
            "outline_id": None,
            "chapter_number": 1,
            "content": "更新后的细纲内容：主角林凡在山村中发现了一块神秘的玉佩，玉佩中蕴含着上古修仙者的传承"
        }
        response = client.put(f"/api/v1/detailed-outlines/{detailed_outline_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["content"] == update_data["content"]
        assert data["data"]["version"] == 2  # 版本应该递增

    def test_delete_detailed_outline_success(self, client: TestClient, sample_project_data):
        """
        测试删除细纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建细纲
        detailed_outline_data = {
            "outline_id": None,
            "chapter_number": 1,
            "content": "第一章细纲：主角林凡在山村中发现了一块神秘的玉佩，从此开启了他的修仙之路"
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)
        detailed_outline_id = create_response.json()["data"]["id"]

        # 删除细纲
        response = client.delete(f"/api/v1/detailed-outlines/{detailed_outline_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_detailed_outlines_list(self, client: TestClient, sample_project_data):
        """
        测试获取细纲列表

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建多个细纲
        for i in range(3):
            detailed_outline_data = {
                "outline_id": None,
                "chapter_number": i + 1,
                "content": f"第{i+1}章细纲内容"
            }
            client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)

        # 获取细纲列表
        response = client.get(f"/api/v1/projects/{project_id}/detailed-outlines")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_detailed_outlines_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取细纲列表的分页功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建5个细纲
        for i in range(5):
            detailed_outline_data = {
                "outline_id": None,
                "chapter_number": i + 1,
                "content": f"第{i+1}章细纲内容"
            }
            client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)

        # 获取第一页（每页2个）
        response = client.get(f"/api/v1/projects/{project_id}/detailed-outlines?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_detailed_outlines_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取细纲列表的排序功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建3个细纲
        for i in range(3):
            detailed_outline_data = {
                "outline_id": None,
                "chapter_number": i + 1,
                "content": f"第{i+1}章细纲内容"
            }
            client.post(f"/api/v1/projects/{project_id}/detailed-outlines", json=detailed_outline_data)

        # 获取排序后的列表（按章节号升序，这是默认排序）
        response = client.get(f"/api/v1/projects/{project_id}/detailed-outlines?sort_by=chapter_number&sort_order=asc")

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