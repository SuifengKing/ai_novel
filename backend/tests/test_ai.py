"""
AI管理模块测试
测试AI配置、对话模板和会话的增删改查功能
"""

import pytest
from fastapi.testclient import TestClient


class TestAIAPIConfig:
    """AI API配置测试类"""

    def test_create_ai_config_success(self, client: TestClient):
        """
        测试创建AI配置成功

        Args:
            client: 测试客户端
        """
        # 创建AI配置
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        response = client.post("/api/v1/ai/api-configs", json=config_data)

        # 打印响应内容用于调试
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应状态码
        assert response.status_code == 201

        # 验证响应数据
        data = response.json()
        assert data["code"] == 201
        assert data["message"] == "创建成功"
        assert data["data"]["provider_name"] == config_data["provider_name"]
        assert data["data"]["api_url"] == config_data["api_url"]
        assert data["data"]["is_enabled"] == config_data["is_enabled"]
        assert "id" in data["data"]

    def test_update_ai_config_success(self, client: TestClient):
        """
        测试更新AI配置成功

        Args:
            client: 测试客户端
        """
        # 先创建一个AI配置
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        create_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = create_response.json()["data"]["id"]

        # 更新AI配置
        update_data = {
            "provider_name": "OpenAI（更新）",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-updated123456789",
            "is_enabled": False
        }
        response = client.put(f"/api/v1/ai/api-configs/{config_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["provider_name"] == update_data["provider_name"]
        assert data["data"]["is_enabled"] == update_data["is_enabled"]

    def test_delete_ai_config_success(self, client: TestClient):
        """
        测试删除AI配置成功

        Args:
            client: 测试客户端
        """
        # 先创建一个AI配置
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        create_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = create_response.json()["data"]["id"]

        # 删除AI配置
        response = client.delete(f"/api/v1/ai/api-configs/{config_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_ai_configs_list(self, client: TestClient):
        """
        测试获取AI配置列表

        Args:
            client: 测试客户端
        """
        # 创建多个AI配置
        for i in range(3):
            config_data = {
                "provider_name": f"服务商{i+1}",
                "api_url": f"https://api.provider{i+1}.com/v1",
                "api_key": f"sk-test{i+1}",
                "is_enabled": i == 0  # 只有第一个是启用的
            }
            client.post("/api/v1/ai/api-configs", json=config_data)

        # 获取AI配置列表
        response = client.get("/api/v1/ai/api-configs")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_ai_configs_with_pagination(self, client: TestClient):
        """
        测试获取AI配置列表的分页功能

        Args:
            client: 测试客户端
        """
        # 创建5个AI配置
        for i in range(5):
            config_data = {
                "provider_name": f"服务商{i+1}",
                "api_url": f"https://api.provider{i+1}.com/v1",
                "api_key": f"sk-test{i+1}",
                "is_enabled": False
            }
            client.post("/api/v1/ai/api-configs", json=config_data)

        # 获取第一页（每页2个）
        response = client.get("/api/v1/ai/api-configs?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_ai_configs_with_sorting(self, client: TestClient):
        """
        测试获取AI配置列表的排序功能

        Args:
            client: 测试客户端
        """
        # 创建3个AI配置
        for i in range(3):
            config_data = {
                "provider_name": f"服务商{i+1}",
                "api_url": f"https://api.provider{i+1}.com/v1",
                "api_key": f"sk-test{i+1}",
                "is_enabled": False
            }
            client.post("/api/v1/ai/api-configs", json=config_data)

        # 获取排序后的列表（按创建时间升序）
        response = client.get("/api/v1/ai/api-configs?sort_by=created_at&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["provider_name"] == "服务商1"
        assert items[1]["provider_name"] == "服务商2"
        assert items[2]["provider_name"] == "服务商3"


class TestAIChatTemplate:
    """AI对话模板测试类"""

    def test_create_chat_template_success(self, client: TestClient):
        """
        测试创建对话模板成功

        Args:
            client: 测试客户端
        """
        # 创建对话模板
        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手，擅长帮助作者构思情节、塑造角色、完善世界观",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        response = client.post("/api/v1/ai/chat-templates", json=template_data)

        # 打印响应内容用于调试
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应状态码
        assert response.status_code == 201

        # 验证响应数据
        data = response.json()
        assert data["code"] == 201
        assert data["message"] == "创建成功"
        assert data["data"]["name"] == template_data["name"]
        assert data["data"]["role_setting"] == template_data["role_setting"]
        assert "id" in data["data"]

    def test_update_chat_template_success(self, client: TestClient):
        """
        测试更新对话模板成功

        Args:
            client: 测试客户端
        """
        # 先创建一个对话模板
        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        create_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = create_response.json()["data"]["id"]

        # 更新对话模板
        update_data = {
            "name": "小说创作助手（更新）",
            "role_setting": "你是一个专业的小说创作助手，擅长帮助作者构思情节、塑造角色、完善世界观"
        }
        response = client.put(f"/api/v1/ai/chat-templates/{template_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["name"] == update_data["name"]

    def test_delete_chat_template_success(self, client: TestClient):
        """
        测试删除对话模板成功

        Args:
            client: 测试客户端
        """
        # 先创建一个对话模板
        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        create_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = create_response.json()["data"]["id"]

        # 删除对话模板
        response = client.delete(f"/api/v1/ai/chat-templates/{template_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_chat_templates_list(self, client: TestClient):
        """
        测试获取对话模板列表

        Args:
            client: 测试客户端
        """
        # 创建多个对话模板
        for i in range(3):
            template_data = {
                "name": f"模板{i+1}",
                "role_setting": f"模板{i+1}的角色设定",
                "system_prompt": f"模板{i+1}的系统提示词"
            }
            client.post("/api/v1/ai/chat-templates", json=template_data)

        # 获取对话模板列表
        response = client.get("/api/v1/ai/chat-templates")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_chat_templates_with_pagination(self, client: TestClient):
        """
        测试获取对话模板列表的分页功能

        Args:
            client: 测试客户端
        """
        # 创建5个对话模板
        for i in range(5):
            template_data = {
                "name": f"模板{i+1}",
                "role_setting": f"模板{i+1}的角色设定",
                "system_prompt": f"模板{i+1}的系统提示词"
            }
            client.post("/api/v1/ai/chat-templates", json=template_data)

        # 获取第一页（每页2个）
        response = client.get("/api/v1/ai/chat-templates?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_chat_templates_with_sorting(self, client: TestClient):
        """
        测试获取对话模板列表的排序功能

        Args:
            client: 测试客户端
        """
        # 创建3个对话模板
        for i in range(3):
            template_data = {
                "name": f"模板{i+1}",
                "role_setting": f"模板{i+1}的角色设定",
                "system_prompt": f"模板{i+1}的系统提示词"
            }
            client.post("/api/v1/ai/chat-templates", json=template_data)

        # 获取排序后的列表（按创建时间升序）
        response = client.get("/api/v1/ai/chat-templates?sort_by=created_at&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["name"] == "模板1"
        assert items[1]["name"] == "模板2"
        assert items[2]["name"] == "模板3"


class TestAIChatSession:
    """AI对话会话测试类"""

    def test_create_chat_session_success(self, client: TestClient):
        """
        测试创建对话会话成功

        Args:
            client: 测试客户端
        """
        # 先创建一个AI配置和对话模板
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建对话会话
        session_data = {
            "session_name": "小说创作讨论",
            "template_id": template_id,
            "api_config_id": config_id
        }
        response = client.post("/api/v1/ai/chat-sessions", json=session_data)

        # 打印响应内容用于调试
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应状态码
        assert response.status_code == 201

        # 验证响应数据
        data = response.json()
        assert data["code"] == 201
        assert data["message"] == "创建成功"
        assert data["data"]["session_name"] == session_data["session_name"]
        assert data["data"]["template_id"] == session_data["template_id"]
        assert data["data"]["api_config_id"] == session_data["api_config_id"]
        assert "id" in data["data"]

    def test_update_chat_session_success(self, client: TestClient):
        """
        测试更新对话会话成功

        Args:
            client: 测试客户端
        """
        # 先创建必要的资源
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建对话会话
        session_data = {
            "session_name": "小说创作讨论",
            "template_id": template_id,
            "api_config_id": config_id
        }
        create_response = client.post("/api/v1/ai/chat-sessions", json=session_data)
        session_id = create_response.json()["data"]["id"]

        # 更新对话会话
        update_data = {
            "session_name": "小说创作讨论（更新）"
        }
        response = client.put(f"/api/v1/ai/chat-sessions/{session_id}", json=update_data)

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "更新成功"
        assert data["data"]["session_name"] == update_data["session_name"]

    def test_delete_chat_session_success(self, client: TestClient):
        """
        测试删除对话会话成功

        Args:
            client: 测试客户端
        """
        # 先创建必要的资源
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建对话会话
        session_data = {
            "session_name": "小说创作讨论",
            "template_id": template_id,
            "api_config_id": config_id
        }
        create_response = client.post("/api/v1/ai/chat-sessions", json=session_data)
        session_id = create_response.json()["data"]["id"]

        # 删除对话会话
        response = client.delete(f"/api/v1/ai/chat-sessions/{session_id}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["message"] == "删除成功"

    def test_get_chat_sessions_list(self, client: TestClient):
        """
        测试获取对话会话列表

        Args:
            client: 测试客户端
        """
        # 先创建必要的资源
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建多个对话会话
        for i in range(3):
            session_data = {
                "session_name": f"会话{i+1}",
                "template_id": template_id,
                "api_config_id": config_id
            }
            client.post("/api/v1/ai/chat-sessions", json=session_data)

        # 获取对话会话列表
        response = client.get("/api/v1/ai/chat-sessions")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        assert data["data"]["total"] == 3

    def test_get_chat_sessions_with_pagination(self, client: TestClient):
        """
        测试获取对话会话列表的分页功能

        Args:
            client: 测试客户端
        """
        # 先创建必要的资源
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建5个对话会话
        for i in range(5):
            session_data = {
                "session_name": f"会话{i+1}",
                "template_id": template_id,
                "api_config_id": config_id
            }
            client.post("/api/v1/ai/chat-sessions", json=session_data)

        # 获取第一页（每页2个）
        response = client.get("/api/v1/ai/chat-sessions?page=1&page_size=2")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 2
        assert data["data"]["page"] == 1
        assert data["data"]["page_size"] == 2
        assert data["data"]["total"] == 5
        assert data["data"]["total_pages"] == 3

    def test_get_chat_sessions_with_sorting(self, client: TestClient):
        """
        测试获取对话会话列表的排序功能

        Args:
            client: 测试客户端
        """
        # 先创建必要的资源
        config_data = {
            "provider_name": "OpenAI",
            "api_url": "https://api.openai.com/v1",
            "api_key": "sk-test123456789",
            "is_enabled": True
        }
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建3个对话会话
        for i in range(3):
            session_data = {
                "session_name": f"会话{i+1}",
                "template_id": template_id,
                "api_config_id": config_id
            }
            client.post("/api/v1/ai/chat-sessions", json=session_data)

        # 获取排序后的列表（按创建时间升序）
        response = client.get("/api/v1/ai/chat-sessions?sort_by=created_at&sort_order=asc")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert len(data["data"]["items"]) == 3
        # 验证排序顺序
        items = data["data"]["items"]
        assert items[0]["session_name"] == "会话1"
        assert items[1]["session_name"] == "会话2"
        assert items[2]["session_name"] == "会话3"