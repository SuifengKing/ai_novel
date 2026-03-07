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


class TestRealAIChat:
    """真实AI对话测试类 - 使用真实的OpenAI API配置"""

    def test_get_models_from_real_api(self, client: TestClient, test_api_config: dict, skip_if_no_api_key):
        """
        测试从真实的OpenAI API获取模型列表

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            此测试使用真实API配置（从环境变量读取）
            验证获取模型列表功能是否正常工作
        """
        # 创建真实的AI配置（使用环境变量中的配置）
        config_data = test_api_config.copy()
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        assert config_response.status_code == 201
        config_id = config_response.json()["data"]["id"]

        # 获取模型列表
        models_response = client.get(f"/api/v1/ai/api-configs/{config_id}/models")

        # 打印响应内容用于调试
        print(f"\n=== 获取模型列表测试 ===")
        print(f"响应状态码: {models_response.status_code}")
        print(f"响应内容: {models_response.json()}")

        # 验证响应状态码
        assert models_response.status_code == 200

        # 验证响应数据
        data = models_response.json()
        assert data["code"] == 200
        assert data["message"] == "获取成功"
        assert "data" in data
        assert "models" in data["data"]
        assert "total" in data["data"]

        # 验证模型列表不为空
        models = data["data"]["models"]
        assert len(models) > 0
        assert data["data"]["total"] > 0

        # 验证每个模型都有必需的字段
        for model in models:
            assert "id" in model
            assert "name" in model

        # 打印模型列表
        print(f"\n可用模型列表（共{len(models)}个）:")
        for model in models:
            print(f"  - {model['id']}")

    def test_send_message_with_real_openai_api(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试使用真实的OpenAI API发送消息

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            此测试使用真实API配置（从环境变量读取）
            需要确保API配置正确且可用
            模型名称通过参数传递，不写死在代码中
        """
        # 创建真实的AI配置（使用环境变量中的配置）
        config_data = test_api_config.copy()
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        assert config_response.status_code == 201
        config_id = config_response.json()["data"]["id"]

        # 创建对话模板
        template_data = {
            "name": "小说创作助手",
            "role_setting": "你是一个专业的小说创作助手",
            "system_prompt": "请以专业的角度回答用户关于小说创作的问题"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        assert template_response.status_code == 201
        template_id = template_response.json()["data"]["id"]

        # 创建对话会话
        session_data = {
            "session_name": "真实API测试会话",
            "template_id": template_id,
            "api_config_id": config_id
        }
        session_response = client.post("/api/v1/ai/chat-sessions", json=session_data)
        assert session_response.status_code == 201
        session_id = session_response.json()["data"]["id"]

        # 发送第一条消息（使用参数传递模型名称，不写死）
        message_data = {
            "role": "user",
            "content": "你好，请简单介绍一下你自己",
            "model_name": test_model_name
        }
        message_response = client.post(f"/api/v1/ai/chat-sessions/{session_id}/messages", json=message_data)

        # 打印响应内容用于调试
        print(f"\n=== 真实API测试 - 第一条消息 ===")
        print(f"响应状态码: {message_response.status_code}")
        print(f"响应内容: {message_response.json()}")

        # 验证响应状态码
        assert message_response.status_code == 201

        # 验证响应数据
        data = message_response.json()
        assert data["code"] == 201
        assert data["message"] == "消息发送成功"
        assert "data" in data
        assert "id" in data["data"]
        assert data["data"]["role"] == "assistant"
        assert len(data["data"]["content"]) > 0  # 确保AI返回了内容

        # 发送第二条消息（测试多轮对话）
        message_data2 = {
            "role": "user",
            "content": "你能帮我构思一个修仙小说的开头吗？",
            "model_name": test_model_name
        }
        message_response2 = client.post(f"/api/v1/ai/chat-sessions/{session_id}/messages", json=message_data2)

        print(f"\n=== 真实API测试 - 第二条消息 ===")
        print(f"响应状态码: {message_response2.status_code}")
        print(f"响应内容: {message_response2.json()}")

        # 验证响应
        assert message_response2.status_code == 201
        data2 = message_response2.json()
        assert data2["code"] == 201
        assert len(data2["data"]["content"]) > 0

        # 获取对话历史
        history_response = client.get(f"/api/v1/ai/chat-sessions/{session_id}/messages")

        print(f"\n=== 真实API测试 - 对话历史 ===")
        print(f"响应状态码: {history_response.status_code}")
        print(f"响应内容: {history_response.json()}")

        # 验证对话历史
        assert history_response.status_code == 200
        history_data = history_response.json()
        assert history_data["code"] == 200
        assert len(history_data["data"]["items"]) == 4  # 2条用户消息 + 2条AI回复

    def test_send_message_with_different_model(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试使用不同的模型发送消息

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            验证模型名称通过参数传递，不写死在代码中
        """
        # 创建AI配置
        config_data = test_api_config.copy()
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        # 创建对话模板
        template_data = {
            "name": "测试模板",
            "role_setting": "你是一个测试助手",
            "system_prompt": "请简短回答"
        }
        template_response = client.post("/api/v1/ai/chat-templates", json=template_data)
        template_id = template_response.json()["data"]["id"]

        # 创建对话会话
        session_data = {
            "session_name": "模型测试会话",
            "template_id": template_id,
            "api_config_id": config_id
        }
        session_response = client.post("/api/v1/ai/chat-sessions", json=session_data)
        session_id = session_response.json()["data"]["id"]

        # 使用环境变量配置的模型发送消息
        message_data = {
            "role": "user",
            "content": "1+1等于几？",
            "model_name": test_model_name
        }
        message_response = client.post(f"/api/v1/ai/chat-sessions/{session_id}/messages", json=message_data)

        print(f"\n=== 模型测试 - {test_model_name} ===")
        print(f"响应状态码: {message_response.status_code}")
        print(f"响应内容: {message_response.json()}")

        # 验证响应
        assert message_response.status_code == 201
        data = message_response.json()
        assert data["code"] == 201
        assert len(data["data"]["content"]) > 0


class TestAIGenerators:
    """AI生成器测试类 - 测试所有生成器功能"""

    def test_inspiration_generator(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试灵感生成器

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            使用真实API生成灵感
            验证生成的灵感列表不为空
        """
        # 创建AI配置
        config_data = test_api_config.copy()
        config_response = client.post("/api/v1/ai/api-configs", json=config_data)
        config_id = config_response.json()["data"]["id"]

        # 调用灵感生成器
        request_data = {
            "api_config_id": config_id,
            "input": "一个关于修仙的故事",
            "count": 3,
            "model_name": test_model_name
        }
        response = client.post("/api/v1/ai/inspiration-generator", json=request_data)

        print(f"\n=== 灵感生成器测试 ===")
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data
        assert "inspirations" in data["data"]
        assert len(data["data"]["inspirations"]) > 0

        # 验证每个灵感都有必需的字段
        for inspiration in data["data"]["inspirations"]:
            assert "type" in inspiration
            assert "content" in inspiration
            assert len(inspiration["content"]) > 0

    def test_worldview_generator(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试世界观生成器

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            使用真实API生成世界观
            验证生成的世界观包含所有必需字段
        """
        # 创建AI配置
        config_data = test_api_config.copy()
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

        # 调用世界观生成器
        request_data = {
            "api_config_id": config_id,
            "project_id": project_id,
            "model_name": test_model_name
        }
        response = client.post("/api/v1/ai/worldview-generator", json=request_data)

        print(f"\n=== 世界观生成器测试 ===")
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data
        assert "era_background" in data["data"]
        assert "geography" in data["data"]
        assert "social_structure" in data["data"]
        assert "culture_customs" in data["data"]
        assert "internal_rules" in data["data"]

    def test_character_generator(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试角色生成器

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            使用真实API生成角色
            验证生成的角色包含所有必需字段
        """
        # 创建AI配置
        config_data = test_api_config.copy()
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

        # 调用角色生成器
        request_data = {
            "api_config_id": config_id,
            "project_id": project_id,
            "character_type": "protagonist",
            "model_name": test_model_name
        }
        response = client.post("/api/v1/ai/character-generator", json=request_data)

        print(f"\n=== 角色生成器测试 ===")
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data
        assert "name" in data["data"]
        assert "appearance" in data["data"]
        assert "personality" in data["data"]
        assert "background_story" in data["data"]
        assert len(data["data"]["name"]) > 0

    def test_outline_generator(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试大纲生成器

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            使用真实API生成大纲
            验证生成的大纲包含内容和结构
        """
        # 创建AI配置
        config_data = test_api_config.copy()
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

        # 调用大纲生成器
        request_data = {
            "api_config_id": config_id,
            "project_id": project_id,
            "character_ids": [],
            "model_name": test_model_name
        }
        response = client.post("/api/v1/ai/outline-generator", json=request_data)

        print(f"\n=== 大纲生成器测试 ===")
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data
        assert "content" in data["data"]
        assert "structure" in data["data"]
        assert len(data["data"]["content"]) > 0

    def test_detailed_outline_generator(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试细纲生成器

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            使用真实API生成细纲
            验证生成的细纲列表不为空
        """
        # 创建AI配置
        config_data = test_api_config.copy()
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

        # 创建大纲
        outline_data = {
            "title": "测试大纲",
            "content": "这是一个测试大纲"
        }
        outline_response = client.post(f"/api/v1/projects/{project_id}/outlines", json=outline_data)
        outline_id = outline_response.json()["data"]["id"]

        # 调用细纲生成器（生成2章）
        request_data = {
            "api_config_id": config_id,
            "project_id": project_id,
            "outline_id": outline_id,
            "chapter_count": 2,
            "model_name": test_model_name
        }
        response = client.post("/api/v1/ai/detailed-outline-generator", json=request_data)

        print(f"\n=== 细纲生成器测试 ===")
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data
        assert "detailed_outlines" in data["data"]
        assert len(data["data"]["detailed_outlines"]) == 2

        # 验证每个细纲都有必需的字段
        for detailed_outline in data["data"]["detailed_outlines"]:
            assert "chapter_number" in detailed_outline
            assert "content" in detailed_outline
            assert len(detailed_outline["content"]) > 0

    def test_chapter_generator(self, client: TestClient, test_api_config: dict, test_model_name: str, skip_if_no_api_key):
        """
        测试章节生成器

        Args:
            client: 测试客户端
            test_api_config: 测试API配置fixture
            test_model_name: 测试模型名称fixture
            skip_if_no_api_key: 如果没有API密钥则跳过测试

        Note:
            使用真实API生成章节
            验证生成的章节包含标题和内容
        """
        # 创建AI配置
        config_data = test_api_config.copy()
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

        # 调用章节生成器
        request_data = {
            "api_config_id": config_id,
            "project_id": project_id,
            "detailed_outline_id": detailed_outline_id,
            "context_chapter_count": 0,
            "model_name": test_model_name
        }
        response = client.post("/api/v1/ai/chapter-generator", json=request_data)

        print(f"\n=== 章节生成器测试 ===")
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")

        # 验证响应
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data
        assert "chapter_number" in data["data"]
        assert "title" in data["data"]
        assert "content" in data["data"]
        assert len(data["data"]["content"]) > 0