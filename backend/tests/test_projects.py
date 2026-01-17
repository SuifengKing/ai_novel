"""
小说项目管理模块测试
测试小说项目的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestProjectAPI:
    """小说项目API测试类"""
    
    def test_create_project_success(self, client: TestClient, sample_project_data):
        """
        测试创建项目成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        response = client.post("/api/v1/projects", json=sample_project_data)
        
        # 验证响应状态码
        assert response.status_code == 201
        
        # 验证响应数据
        data = response.json()
        assert data["code"] == 201
        assert data["message"] == "创建成功"
        assert data["data"]["name"] == sample_project_data["name"]
        assert data["data"]["theme"] == sample_project_data["theme"]
        assert "id" in data["data"]
        assert "created_at" in data["data"]
    
    def test_create_project_missing_name(self, client: TestClient):
        """
        测试创建项目时缺少name字段
        
        Args:
            client: 测试客户端
        """
        response = client.post("/api/v1/projects", json={
            "theme": "修仙世界",
            "genre": "玄幻"
        })
        
        # 验证响应状态码（应该返回422验证错误）
        assert response.status_code == 422
    
    def test_get_project_by_id_success(self, client: TestClient, sample_project_data):
        """
        测试根据ID获取项目成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 获取项目
        response = client.get(f"/api/v1/projects/{project_id}")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == project_id
        assert data["data"]["name"] == sample_project_data["name"]
    
    def test_get_project_by_id_not_found(self, client: TestClient):
        """
        测试获取不存在的项目
        
        Args:
            client: 测试客户端
        """
        response = client.get("/api/v1/projects/99999")
        
        # 验证响应状态码
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
    
    def test_update_project_success(self, client: TestClient, sample_project_data):
        """
        测试更新项目成功
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 更新项目
        update_data = {
            "name": "更新后的项目名称",
            "description": "更新后的描述"
        }
        response = client.put(f"/api/v1/projects/{project_id}", json=update_data)
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["name"] == update_data["name"]
        assert data["data"]["description"] == update_data["description"]
    
    def test_delete_project_success(self, client: TestClient, sample_project_data):
        """
        测试删除项目成功（软删除）
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 先创建一个项目
        create_response = client.post("/api/v1/projects", json=sample_project_data)
        project_id = create_response.json()["data"]["id"]
        
        # 删除项目
        response = client.delete(f"/api/v1/projects/{project_id}")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"
        
        # 验证项目已被软删除（再次查询应该返回404）
        get_response = client.get(f"/api/v1/projects/{project_id}")
        assert get_response.status_code == 404
    
    def test_get_projects_list(self, client: TestClient, sample_project_data):
        """
        测试获取项目列表
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 创建多个项目
        for i in range(3):
            project_data = sample_project_data.copy()
            project_data["name"] = f"测试项目{i+1}"
            client.post("/api/v1/projects", json=project_data)
        
        # 获取项目列表
        response = client.get("/api/v1/projects")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3
        assert data["data"]["page"] == 1
    
    def test_get_projects_with_pagination(self, client: TestClient, sample_project_data):
        """
        测试获取项目列表的分页功能
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 创建5个项目
        for i in range(5):
            project_data = sample_project_data.copy()
            project_data["name"] = f"测试项目{i+1}"
            client.post("/api/v1/projects", json=project_data)
        
        # 获取第一页（每页2个）
        response = client.get("/api/v1/projects?page=1&page_size=2")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]["items"]) == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3
    
    def test_get_projects_with_sorting(self, client: TestClient, sample_project_data):
        """
        测试获取项目列表的排序功能
        
        Args:
            client: 测试客户端
            sample_project_data: 示例项目数据
        """
        # 创建3个项目
        project_names = ["项目C", "项目A", "项目B"]
        for name in project_names:
            project_data = sample_project_data.copy()
            project_data["name"] = name
            client.post("/api/v1/projects", json=project_data)
        
        # 按名称升序排序
        response = client.get("/api/v1/projects?sort_by=name&sort_order=asc")
        
        # 验证响应
        assert response.status_code == 200
        data = response.json()
        items = data["data"]["items"]
        assert items[0]["name"] == "项目A"
        assert items[1]["name"] == "项目B"
        assert items[2]["name"] == "项目C"