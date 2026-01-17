"""
大纲管理模块测试
测试大纲的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestOutlineAPI:
    """大纲API测试类"""

    def test_create_outline_success(self, client: TestClient, sample_project_data):
        """
        测试创建大纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建大纲
        outline_data = {
            "content": "这是一个关于修仙世界的大纲，讲述了主角从凡人成长为一代宗师的故事",
            "structure": {
                "第一卷": "凡人篇",
                "第二卷": "修仙篇",
                "第三卷": "宗师篇"
            },
            "is_active": True
        }
        response = client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)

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
        assert data["data"]["content"] == outline_data["content"]
        assert data["data"]["structure"] == outline_data["structure"]
        assert data["data"]["is_active"] == outline_data["is_active"]
        assert "id" in data["data"]

    def test_get_outline_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取大纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建大纲
        outline_data = {
            "content": "这是一个关于修仙世界的大纲，讲述了主角从凡人成长为一代宗师的故事",
            "structure": {
                "第一卷": "凡人篇",
                "第二卷": "修仙篇",
                "第三卷": "宗师篇"
            },
            "is_active": True
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)
        outline_id = create_response.json()["data"]["id"]

        # 获取大纲
        response = client.get(f"/api/v1/outlines/{outline_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == outline_id
        assert data["data"]["content"] == outline_data["content"]

    def test_get_outline_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的大纲

        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/outlines/99999")

        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data

    def test_update_outline_success(self, client: TestClient, sample_project_data):
        """
        测试更新大纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建大纲
        outline_data = {
            "content": "这是一个关于修仙世界的大纲，讲述了主角从凡人成长为一代宗师的故事",
            "structure": {
                "第一卷": "凡人篇",
                "第二卷": "修仙篇",
                "第三卷": "宗师篇"
            },
            "is_active": True
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)
        outline_id = create_response.json()["data"]["id"]

        # 更新大纲
        update_data = {
            "content": "更新后的大纲内容，增加了更多细节",
            "structure": {
                "第一卷": "凡人篇",
                "第二卷": "修仙篇",
                "第三卷": "宗师篇",
                "第四卷": "飞升篇"
            },
            "is_active": False
        }
        response = client.put(f"/api/v1/outlines/{outline_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["content"] == update_data["content"]
        assert data["data"]["is_active"] == update_data["is_active"]

    def test_delete_outline_success(self, client: TestClient, sample_project_data):
        """
        测试删除大纲成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建大纲
        outline_data = {
            "content": "这是一个关于修仙世界的大纲，讲述了主角从凡人成长为一代宗师的故事",
            "structure": {
                "第一卷": "凡人篇",
                "第二卷": "修仙篇",
                "第三卷": "宗师篇"
            },
            "is_active": True
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)
        outline_id = create_response.json()["data"]["id"]

        # 删除大纲
        response = client.delete(f"/api/v1/outlines/{outline_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_outlines_list(self, client: TestClient, sample_project_data):
        """
        测试获取大纲列表

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建多个大纲
        for i in range(3):
            outline_data = {
                "content": f"大纲{i+1}的内容",
                "structure": {
                    "第一卷": f"第一卷{i+1}",
                    "第二卷": f"第二卷{i+1}"
                },
                "is_active": i == 0  # 只有第一个是激活的
            }
            client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)

        # 获取大纲列表
        response = client.get(f"/api/v1/projects/{project_id}/outlines")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_outlines_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取大纲列表的分页功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建5个大纲
        for i in range(5):
            outline_data = {
                "content": f"大纲{i+1}的内容",
                "structure": {
                    "第一卷": f"第一卷{i+1}",
                    "第二卷": f"第二卷{i+1}"
                },
                "is_active": False
            }
            client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)

        # 获取第一页（每页2个）
        response = client.get(f"/api/v1/projects/{project_id}/outlines?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_outlines_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取大纲列表的排序功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建3个大纲
        for i in range(3):
            outline_data = {
                "content": f"大纲{i+1}的内容",
                "structure": {
                    "第一卷": f"第一卷{i+1}",
                    "第二卷": f"第二卷{i+1}"
                },
                "is_active": False
            }
            client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)

        # 获取排序后的列表（按创建时间升序）
        response = client.get(f"/api/v1/projects/{project_id}/outlines?sort_by=created_at&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["content"] == "大纲1的内容"
        assert items[1]["content"] == "大纲2的内容"
        assert items[2]["content"] == "大纲3的内容"