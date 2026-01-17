"""
角色管理模块测试
测试角色的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestCharacterAPI:
    """角色API测试类"""

    def test_create_character_success(self, client: TestClient, sample_project_data):
        """
        测试创建角色成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建角色
        character_data = {
            "name": "林凡",
            "age": 18,
            "appearance": "身材修长，面容清秀",
            "personality": "坚韧不拔",
            "background_story": "出生于偏远山村",
            "abilities": "修炼天赋极高",
            "growth_arc": "从山村少年成长为一代宗师",
            "relationships": {"friends": ["张三"], "enemies": ["王五"]}
        }
        response = client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)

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
        assert data["data"]["name"] == character_data["name"]
        assert data["data"]["age"] == character_data["age"]
        assert data["data"]["appearance"] == character_data["appearance"]
        assert data["data"]["personality"] == character_data["personality"]
        assert data["data"]["background_story"] == character_data["background_story"]
        assert data["data"]["abilities"] == character_data["abilities"]
        assert data["data"]["growth_arc"] == character_data["growth_arc"]
        assert data["data"]["relationships"] == character_data["relationships"]
        assert "id" in data["data"]

    def test_get_character_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取角色成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建角色
        character_data = {
            "name": "林凡",
            "age": 18,
            "appearance": "身材修长，面容清秀",
            "personality": "坚韧不拔",
            "background_story": "出生于偏远山村",
            "abilities": "修炼天赋极高",
            "growth_arc": "从山村少年成长为一代宗师",
            "relationships": {"friends": ["张三"], "enemies": ["王五"]}
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)
        character_id = create_response.json()["data"]["id"]

        # 获取角色
        response = client.get(f"/api/v1/characters/{character_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == character_id
        assert data["data"]["name"] == character_data["name"]

    def test_get_character_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的角色

        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/characters/99999")

        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data

    def test_update_character_success(self, client: TestClient, sample_project_data):
        """
        测试更新角色成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建角色
        character_data = {
            "name": "林凡",
            "age": 18,
            "appearance": "身材修长，面容清秀",
            "personality": "坚韧不拔",
            "background_story": "出生于偏远山村",
            "abilities": "修炼天赋极高",
            "growth_arc": "从山村少年成长为一代宗师",
            "relationships": {"friends": ["张三"], "enemies": ["王五"]}
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)
        character_id = create_response.json()["data"]["id"]

        # 更新角色
        update_data = {
            "name": "林凡（更新）",
            "age": 19,
            "appearance": "身材修长，面容清秀，气质非凡",
            "personality": "坚韧不拔，心怀正义"
        }
        response = client.put(f"/api/v1/characters/{character_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["name"] == update_data["name"]
        assert data["data"]["age"] == update_data["age"]
        assert data["data"]["version"] == 2  # 版本应该递增

    def test_delete_character_success(self, client: TestClient, sample_project_data):
        """
        测试删除角色成功

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建角色
        character_data = {
            "name": "林凡",
            "age": 18,
            "appearance": "身材修长，面容清秀",
            "personality": "坚韧不拔",
            "background_story": "出生于偏远山村",
            "abilities": "修炼天赋极高",
            "growth_arc": "从山村少年成长为一代宗师",
            "relationships": {"friends": ["张三"], "enemies": ["王五"]}
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)
        character_id = create_response.json()["data"]["id"]

        # 删除角色
        response = client.delete(f"/api/v1/characters/{character_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_characters_list(self, client: TestClient, sample_project_data):
        """
        测试获取角色列表

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建多个角色
        for i in range(3):
            character_data = {
                "name": f"角色{i+1}",
                "age": 18 + i,
                "appearance": f"角色{i+1}的外貌描述",
                "personality": f"角色{i+1}的性格特征",
                "background_story": f"角色{i+1}的故事背景",
                "abilities": f"角色{i+1}的能力描述",
                "growth_arc": f"角色{i+1}的成长弧线",
                "relationships": {"friends": ["张三"], "enemies": ["王五"]}
            }
            client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)

        # 获取角色列表
        response = client.get(f"/api/v1/projects/{project_id}/characters")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_characters_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取角色列表的分页功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建5个角色
        for i in range(5):
            character_data = {
                "name": f"角色{i+1}",
                "age": 18 + i,
                "appearance": f"角色{i+1}的外貌描述",
                "personality": f"角色{i+1}的性格特征",
                "background_story": f"角色{i+1}的故事背景",
                "abilities": f"角色{i+1}的能力描述",
                "growth_arc": f"角色{i+1}的成长弧线",
                "relationships": {"friends": ["张三"], "enemies": ["王五"]}
            }
            client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)

        # 获取第一页（每页2个）
        response = client.get(f"/api/v1/projects/{project_id}/characters?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_characters_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取角色列表的排序功能

        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]

        # 创建3个角色
        for i in range(3):
            character_data = {
                "name": f"角色{i+1}",
                "age": 18 + i,
                "appearance": f"角色{i+1}的外貌描述",
                "personality": f"角色{i+1}的性格特征",
                "background_story": f"角色{i+1}的故事背景",
                "abilities": f"角色{i+1}的能力描述",
                "growth_arc": f"角色{i+1}的成长弧线",
                "relationships": {"friends": ["张三"], "enemies": ["王五"]}
            }
            client.post(f"/api/v1/projects/{project_id}/characters", json=character_data)

        # 获取排序后的列表（按创建时间升序）
        response = client.get(f"/api/v1/projects/{project_id}/characters?sort_by=created_at&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["name"] == "角色1"
        assert items[1]["name"] == "角色2"
        assert items[2]["name"] == "角色3"