"""
灵感功能测试用例
"""

import pytest
from fastapi.testclient import TestClient


class TestInspirations:
    """灵感功能测试类"""
    
    def test_create_inspiration(self, client: TestClient, test_api_config):
        """测试创建灵感（生成并保存）"""
        request_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "风格：创意\n关键词：冒险、魔法",
            "count": 3,
            "model_name": "gpt-3.5-turbo",
            "keywords": ["冒险", "魔法"],
            "style": "创意",
            "title": "创意风格灵感"
        }
        
        response = client.post("/api/v1/inspirations", json=request_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["code"] == 201
        assert "data" in data
        assert data["data"]["title"] == "创意风格灵感"
        assert data["data"]["is_favorite"] == False
        assert data["data"]["style"] == "创意"
        assert data["data"]["keywords"] == ["冒险", "魔法"]
    
    def test_create_inspiration_without_style(self, client: TestClient, test_api_config):
        """测试创建灵感（不指定风格）"""
        request_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "关键词：冒险、魔法",
            "count": 2,
            "keywords": ["冒险", "魔法"]
        }
        
        response = client.post("/api/v1/inspirations", json=request_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["code"] == 201
        assert data["data"]["style"] is None
        assert data["data"]["keywords"] == ["冒险", "魔法"]
    
    def test_create_inspiration_with_custom_style(self, client: TestClient, test_api_config):
        """测试创建灵感（使用自定义风格）"""
        request_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "风格：暗黑赛博朋克\n关键词：黑客",
            "count": 1,
            "style": "暗黑赛博朋克",
            "keywords": ["黑客"]
        }
        
        response = client.post("/api/v1/inspirations", json=request_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["code"] == 201
        assert data["data"]["style"] == "暗黑赛博朋克"
    
    def test_get_inspirations_empty(self, client: TestClient):
        """测试获取灵感列表（空列表）"""
        response = client.get("/api/v1/inspirations")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "items" in data["data"]
        assert data["data"]["total"] == 0
    
    def test_get_inspirations(self, client: TestClient, test_api_config):
        """测试获取灵感列表"""
        # 先创建一个灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "测试灵感",
            "count": 1
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        
        # 获取列表
        response = client.get("/api/v1/inspirations")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) >= 1
        assert data["data"]["total"] >= 1
    
    def test_get_inspirations_with_pagination(self, client: TestClient, test_api_config):
        """测试获取灵感列表（分页）"""
        # 创建3个灵感
        for i in range(3):
            create_data = {
                "api_config_id": test_api_config.id,
                "custom_prompt": f"测试灵感 {i+1}",
                "count": 1
            }
            client.post("/api/v1/inspirations", json=create_data)
        
        # 获取第一页（每页2条）
        response = client.get("/api/v1/inspirations?page=1&page_size=2")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total_pages"] >= 2
    
    def test_get_inspirations_filter_by_favorite(self, client: TestClient, test_api_config):
        """测试获取灵感列表（按收藏状态过滤）"""
        # 创建两个灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "测试灵感",
            "count": 1
        }
        response1 = client.post("/api/v1/inspirations", json=create_data)
        response2 = client.post("/api/v1/inspirations", json=create_data)
        
        # 收藏第一个
        inspiration_id = response1.json()["data"]["id"]
        client.put(
            f"/api/v1/inspirations/{inspiration_id}/favorite",
            json={"is_favorite": True}
        )
        
        # 查询收藏的灵感
        response = client.get("/api/v1/inspirations?is_favorite=true")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) >= 1
        assert all(item["is_favorite"] for item in data["data"]["items"])
    
    def test_get_inspirations_filter_by_style(self, client: TestClient, test_api_config):
        """测试获取灵感列表（按风格过滤）"""
        # 创建不同风格的灵感
        styles = ["创意", "悬疑", "浪漫"]
        for style in styles:
            create_data = {
                "api_config_id": test_api_config.id,
                "custom_prompt": f"风格：{style}",
                "count": 1,
                "style": style
            }
            client.post("/api/v1/inspirations", json=create_data)
        
        # 查询"创意"风格的灵感
        response = client.get("/api/v1/inspirations?style=创意")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert all(item["style"] == "创意" for item in data["data"]["items"])
    
    def test_get_inspirations_search_by_keyword(self, client: TestClient, test_api_config):
        """测试获取灵感列表（关键词搜索）"""
        # 创建包含特定关键词的灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "关于勇敢的少年的故事",
            "count": 1,
            "keywords": ["勇敢", "少年"]
        }
        client.post("/api/v1/inspirations", json=create_data)
        
        # 搜索"勇敢"
        response = client.get("/api/v1/inspirations?keyword=勇敢")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) >= 1
    
    def test_get_inspiration_by_id(self, client: TestClient, test_api_config):
        """测试获取灵感详情"""
        # 创建一个灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "测试灵感详情",
            "count": 1,
            "title": "测试标题"
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 获取详情
        response = client.get(f"/api/v1/inspirations/{inspiration_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["id"] == inspiration_id
        assert data["data"]["title"] == "测试标题"
    
    def test_get_inspiration_not_found(self, client: TestClient):
        """测试获取不存在的灵感详情"""
        response = client.get("/api/v1/inspirations/999999")
        
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
        assert "不存在" in data["detail"]
    
    def test_update_inspiration(self, client: TestClient, test_api_config):
        """测试更新灵感"""
        # 创建一个灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "原内容",
            "count": 1,
            "title": "原标题"
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 更新
        update_data = {
            "title": "更新后的标题",
            "content": "更新后的内容",
            "style": "悬疑"
        }
        response = client.put(f"/api/v1/inspirations/{inspiration_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["title"] == "更新后的标题"
        assert data["data"]["style"] == "悬疑"
    
    def test_update_inspiration_not_found(self, client: TestClient):
        """测试更新不存在的灵感"""
        update_data = {
            "title": "测试"
        }
        response = client.put("/api/v1/inspirations/999999", json=update_data)
        
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
    
    def test_toggle_favorite_to_true(self, client: TestClient, test_api_config):
        """测试切换收藏状态（收藏）"""
        # 创建一个灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "测试收藏",
            "count": 1
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 切换为收藏
        response = client.put(
            f"/api/v1/inspirations/{inspiration_id}/favorite",
            json={"is_favorite": True}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["is_favorite"] == True
    
    def test_toggle_favorite_to_false(self, client: TestClient, test_api_config):
        """测试切换收藏状态（取消收藏）"""
        # 创建一个灵感并收藏
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "测试取消收藏",
            "count": 1
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 先收藏
        client.put(
            f"/api/v1/inspirations/{inspiration_id}/favorite",
            json={"is_favorite": True}
        )
        
        # 取消收藏
        response = client.put(
            f"/api/v1/inspirations/{inspiration_id}/favorite",
            json={"is_favorite": False}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["is_favorite"] == False
    
    def test_toggle_favorite_not_found(self, client: TestClient):
        """测试切换不存在灵感的收藏状态"""
        response = client.put(
            "/api/v1/inspirations/999999/favorite",
            json={"is_favorite": True}
        )
        
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
    
    def test_delete_inspiration(self, client: TestClient, test_api_config):
        """测试删除灵感（软删除）"""
        # 创建一个灵感
        create_data = {
            "api_config_id": test_api_config.id,
            "custom_prompt": "测试删除",
            "count": 1
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 删除
        response = client.delete(f"/api/v1/inspirations/{inspiration_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        
        # 验证已删除（无法获取详情）
        get_response = client.get(f"/api/v1/inspirations/{inspiration_id}")
        assert get_response.status_code == 404
    
    def test_delete_inspiration_not_found(self, client: TestClient):
        """测试删除不存在的灵感"""
        response = client.delete("/api/v1/inspirations/999999")
        
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
    
    def test_create_inspiration_validation_error(self, client: TestClient):
        """测试创建灵感验证错误（缺少必填字段）"""
        request_data = {
            "count": 3
        }
        
        response = client.post("/api/v1/inspirations", json=request_data)
        
        # 应该返回400错误
        assert response.status_code == 400
    
    def test_create_inspiration_count_validation(self, client: TestClient):
        """测试创建灵感数量验证（超出范围）"""
        request_data = {
            "api_config_id": 1,
            "custom_prompt": "测试",
            "count": 15  # 超过最大值10
        }
        
        response = client.post("/api/v1/inspirations", json=request_data)
        
        # 应该返回422验证错误
        assert response.status_code == 422