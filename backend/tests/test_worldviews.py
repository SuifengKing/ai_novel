"""
世界观管理模块测试
测试世界观的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestWorldviewAPI:
    """世界观API测试类"""
    
    def test_create_worldview_success(self, client: TestClient, sample_project_data):
        """
        测试创建世界观成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建世界观
        worldview_data = {
            "era_background": "古代修仙时代",
            "geography": "九州大陆",
            "social_structure": "宗门、家族、散修",
            "culture_customs": "崇尚实力",
            "internal_rules": "炼气、筑基、金丹",
            "is_active": True
        }
        response = client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        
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
        assert data["data"]["era_background"] == worldview_data["era_background"]
        assert data["data"]["is_active"] == True
        assert "id" in data["data"]
    
    def test_get_worldview_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取世界观成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建世界观
        worldview_data = {
            "era_background": "古代修仙时代",
            "geography": "九州大陆",
            "social_structure": "宗门、家族、散修",
            "culture_customs": "崇尚实力",
            "internal_rules": "炼气、筑基、金丹",
            "is_active": True
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        worldview_id = create_response.json()["data"]["id"]
        
        # 获取世界观
        response = client.get(f"/api/v1/worldviews/{worldview_id}")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == worldview_id
        assert data["data"]["era_background"] == worldview_data["era_background"]
    
    def test_get_worldview_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的世界观
        
        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/worldviews/99999")
        
        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
    
    def test_update_worldview_success(self, client: TestClient, sample_project_data):
        """
        测试更新世界观成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建世界观
        worldview_data = {
            "era_background": "古代修仙时代",
            "geography": "九州大陆",
            "social_structure": "宗门、家族、散修",
            "culture_customs": "崇尚实力",
            "internal_rules": "炼气、筑基、金丹",
            "is_active": True
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        worldview_id = create_response.json()["data"]["id"]
        
        # 更新世界观
        update_data = {
            "era_background": "古代修仙时代（更新）",
            "geography": "九州大陆",
            "social_structure": "宗门、家族、散修",
            "culture_customs": "崇尚实力",
            "internal_rules": "炼气、筑基、金丹、元婴",
            "is_active": False
        }
        response = client.put(f"/api/v1/worldviews/{worldview_id}", json=update_data)
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["era_background"] == update_data["era_background"]
        assert data["data"]["version"] == 2  # 版本应该递增
    
    def test_delete_worldview_success(self, client: TestClient, sample_project_data):
        """
        测试删除世界观成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建世界观
        worldview_data = {
            "era_background": "古代修仙时代",
            "geography": "九州大陆",
            "social_structure": "宗门、家族、散修",
            "culture_customs": "崇尚实力",
            "internal_rules": "炼气、筑基、金丹",
            "is_active": True
        }
        create_response = client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        worldview_id = create_response.json()["data"]["id"]
        
        # 删除世界观
        response = client.delete(f"/api/v1/worldviews/{worldview_id}")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"
    
    def test_get_worldviews_list(self, client: TestClient, sample_project_data):
        """
        测试获取世界观列表
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建多个世界观
        for i in range(3):
            worldview_data = {
                "era_background": f"古代修仙时代{i+1}",
                "geography": "九州大陆",
                "social_structure": "宗门、家族、散修",
                "culture_customs": "崇尚实力",
                "internal_rules": "炼气、筑基、金丹",
                "is_active": i == 0  # 只有第一个是激活的
            }
            client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        
        # 获取世界观列表
        response = client.get(f"/api/v1/projects/{project_id}/worldviews")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3
    
    def test_get_worldviews_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取世界观列表的分页功能
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建5个世界观
        for i in range(5):
            worldview_data = {
                "era_background": f"古代修仙时代{i+1}",
                "geography": "九州大陆",
                "social_structure": "宗门、家族、散修",
                "culture_customs": "崇尚实力",
                "internal_rules": "炼气、筑基、金丹",
                "is_active": False
            }
            client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        
        # 获取第一页（每页2个）
        response = client.get(f"/api/v1/projects/{project_id}/worldviews?page=1&page_size=2")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3
    
    def test_get_worldviews_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取世界观列表的排序功能
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 创建3个世界观
        for i in range(3):
            worldview_data = {
                "era_background": f"古代修仙时代{i+1}",
                "geography": "九州大陆",
                "social_structure": "宗门、家族、散修",
                "culture_customs": "崇尚实力",
                "internal_rules": "炼气、筑基、金丹",
                "is_active": False
            }
            client.post(f"/api/v1/projects/{project_id}/worldviews", json=worldview_data)
        
        # 获取排序后的列表（按创建时间升序）
        response = client.get(f"/api/v1/projects/{project_id}/worldviews?sort_by=created_at&sort_order=asc")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["era_background"] == "古代修仙时代1"
        assert items[1]["era_background"] == "古代修仙时代2"
        assert items[2]["era_background"] == "古代修仙时代3"