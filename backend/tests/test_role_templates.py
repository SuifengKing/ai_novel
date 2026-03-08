# -*- coding: utf-8 -*-
"""
角色模板API测试
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.database import get_db
from app.models.role_template import RoleTemplate
from app.services.role_template_service import RoleTemplateService
from app.schemas.role_template import RoleTemplateCreate, RoleTemplateQueryParams


client = TestClient(app)


class TestRoleTemplate:
    """角色模板测试类"""
    
    def test_create_role_template_success(self, db_session: Session):
        """测试创建角色模板成功"""
        template_data = {
            "name": "测试角色",
            "description": "这是一个测试角色模板",
            "system_prompt": "你是一个测试角色，专门用于测试。",
            "default_for": "test",
            "version": 1,
            "is_active": True
        }
        
        response = client.post("/api/v1/ai/role-templates", json=template_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["code"] == 201
        assert data["data"]["name"] == "测试角色"
        assert data["data"]["default_for"] == "test"
    
    def test_get_role_templates_list(self, db_session: Session):
        """测试获取角色模板列表"""
        response = client.get("/api/v1/ai/role-templates")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "items" in data["data"]
        assert "total" in data["data"]
    
    def test_get_role_template_by_id(self, db_session: Session):
        """测试根据ID获取角色模板"""
        # 先创建一个模板
        template = RoleTemplateService.create_role_template(
            db_session,
            RoleTemplateCreate(
                name="测试角色2",
                description="描述",
                system_prompt="系统提示词",
                default_for="test2"
            )
        )
        
        response = client.get(f"/api/v1/ai/role-templates/{template.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["data"]["name"] == "测试角色2"
    
    def test_get_default_role_template_by_generator(self, db_session: Session):
        """测试根据生成器类型获取默认角色模板"""
        # 应该能获取到inspiration的默认模板（网文主编）
        response = client.get("/api/v1/ai/role-templates/generator/inspiration")
        
        assert response.status_code == 200
        data = response.json()
        assert data["data"]["default_for"] == "inspiration"
        assert data["data"]["name"] == "网文主编"
    
    def test_update_role_template(self, db_session: Session):
        """测试更新角色模板"""
        # 先创建一个模板
        template = RoleTemplateService.create_role_template(
            db_session,
            RoleTemplateCreate(
                name="更新前名称",
                description="描述",
                system_prompt="系统提示词",
                default_for="test3"
            )
        )
        
        update_data = {
            "name": "更新后名称",
            "description": "更新后的描述"
        }
        
        response = client.put(f"/api/v1/ai/role-templates/{template.id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["data"]["name"] == "更新后名称"
    
    def test_delete_role_template(self, db_session: Session):
        """测试删除角色模板（软删除）"""
        # 先创建一个模板
        template = RoleTemplateService.create_role_template(
            db_session,
            RoleTemplateCreate(
                name="待删除角色",
                description="描述",
                system_prompt="系统提示词",
                default_for="test4"
            )
        )
        
        response = client.delete(f"/api/v1/ai/role-templates/{template.id}")
        
        assert response.status_code == 200
        
        # 验证已被软删除
        deleted_template = RoleTemplateService.get_role_template_by_id(db_session, template.id)
        assert deleted_template is None
    
    def test_filter_by_default_for(self, db_session: Session):
        """测试按生成器类型过滤"""
        response = client.get("/api/v1/ai/role-templates?default_for=inspiration")
        
        assert response.status_code == 200
        data = response.json()
        # 所有返回的模板都应该是inspiration类型
        for item in data["data"]["items"]:
            assert item["default_for"] == "inspiration"
    
    def test_filter_by_is_active(self, db_session: Session):
        """测试按启用状态过滤"""
        response = client.get("/api/v1/ai/role-templates?is_active=true")
        
        assert response.status_code == 200
        data = response.json()
        # 所有返回的模板都应该是启用状态
        for item in data["data"]["items"]:
            assert item["is_active"] == True


# pytest fixture for database session
@pytest.fixture(scope="function")
def db_session():
    """创建数据库会话"""
    from app.database import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
