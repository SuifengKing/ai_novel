"""
场景库管理模块测试
测试场景的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestSceneAPI:
    """场景API测试类"""

    def test_create_scene_success(self, client: TestClient, sample_project_data):
        """
        测试创建场景成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建场景
        scene_data = {
            "name": "青云宗大殿",
            "description": "青云宗的主殿，用于重要会议和仪式",
            "scene_type": "宗门建筑"
        }
        response = client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)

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
        assert data["data"]["name"] == scene_data["name"]
        assert data["data"]["description"] == scene_data["description"]
        assert data["data"]["scene_type"] == scene_data["scene_type"]
        assert "id" in data["data"]

    def test_get_scene_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取场景成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建场景
        scene_data = {
            "name": "青云宗大殿",
            "description": "青云宗的主殿，用于重要会议和仪式",
            "scene_type": "宗门建筑"
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)
        scene_id = create_response.json()["data"]["id"]

        # 获取场景
        response = client.get(f"/api/v1/scenes/{scene_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == scene_id
        assert data["data"]["name"] == scene_data["name"]

    def test_get_scene_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的场景

        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/scenes/99999")

        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data

    def test_update_scene_success(self, client: TestClient, sample_project_data):
        """
        测试更新场景成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建场景
        scene_data = {
            "name": "青云宗大殿",
            "description": "青云宗的主殿，用于重要会议和仪式",
            "scene_type": "宗门建筑"
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)
        scene_id = create_response.json()["data"]["id"]

        # 更新场景
        update_data = {
            "name": "青云宗大殿（更新）",
            "description": "更新后的描述",
            "scene_type": "重要建筑"
        }
        response = client.put(f"/api/v1/scenes/{scene_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["name"] == update_data["name"]
        assert data["data"]["version"] == 2  # 版本应该递增

    def test_delete_scene_success(self, client: TestClient, sample_project_data):
        """
        测试删除场景成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建场景
        scene_data = {
            "name": "青云宗大殿",
            "description": "青云宗的主殿，用于重要会议和仪式",
            "scene_type": "宗门建筑"
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)
        scene_id = create_response.json()["data"]["id"]

        # 删除场景
        response = client.delete(f"/api/v1/scenes/{scene_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_scenes_list(self, client: TestClient, sample_project_data):
        """
        测试获取场景列表

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建多个场景
        for i in range(3):
            scene_data = {
                "name": f"场景{i+1}",
                "description": f"场景{i+1}的描述",
                "scene_type": "宗门建筑"
            }
            client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)

        # 获取场景列表
        response = client.get(f"/api/v1/projects/{project_id}/scenes")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_scenes_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取场景列表的分页功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建5个场景
        for i in range(5):
            scene_data = {
                "name": f"场景{i+1}",
                "description": f"场景{i+1}的描述",
                "scene_type": "宗门建筑"
            }
            client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)

        # 获取第一页（每页2个）
        response = client.get(f"/api/v1/projects/{project_id}/scenes?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_scenes_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取场景列表的排序功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建3个场景
        for i in range(3):
            scene_data = {
                "name": f"场景{i+1}",
                "description": f"场景{i+1}的描述",
                "scene_type": "宗门建筑"
            }
            client.post(f"/api/v1/projects/{project_id}/scenes", json=scene_data)

        # 获取排序后的列表（按创建时间升序）
        response = client.get(f"/api/v1/projects/{project_id}/scenes?sort_by=created_at&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["name"] == "场景1"
        assert items[1]["name"] == "场景2"
        assert items[2]["name"] == "场景3"