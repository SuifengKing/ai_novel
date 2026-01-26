"""
角色管理服务
负责处理角色相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc
import json

from app.models.character import Character
from app.schemas.character import CharacterCreate, CharacterUpdate, CharacterQueryParams


class CharacterService:
    """
    角色管理服务类
    
    提供角色的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    支持版本管理和人物关系网络存储
    """
    
    @staticmethod
    def create_character(
        db: Session,
        project_id: int,
        character_data: CharacterCreate
    ) -> Character:
        """
        创建角色
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            character_data: 创建角色的请求数据
            
        Returns:
            Character: 创建的角色对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 处理relationships字段：如果是对象则转换为JSON字符串，如果是字符串则直接使用
            relationships_value = character_data.relationships
            if relationships_value is not None and not isinstance(relationships_value, str):
                relationships_value = json.dumps(relationships_value, ensure_ascii=False)
            
            # 创建角色对象
            character = Character(
                project_id=project_id,
                version=1,  # 初始版本为1
                name=character_data.name,
                age=character_data.age,
                appearance=character_data.appearance,
                personality=character_data.personality,
                background_story=character_data.background_story,
                abilities=character_data.abilities,
                growth_arc=character_data.growth_arc,
                relationships=relationships_value,
                others=character_data.others
            )
            
            # 保存到数据库
            db.add(character)
            db.commit()
            db.refresh(character)
            
            return character
        except Exception as e:
            db.rollback()
            raise Exception(f"创建角色失败: {str(e)}")
    
    @staticmethod
    def get_character_by_id(db: Session, character_id: int) -> Optional[Character]:
        """
        根据ID获取角色
        
        Args:
            db: 数据库会话
            character_id: 角色ID
            
        Returns:
            Optional[Character]: 角色对象，不存在则返回None
        """
        return db.query(Character).filter(
            Character.id == character_id,
            Character.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_character(
        db: Session,
        character_id: int,
        character_data: CharacterUpdate
    ) -> Optional[Character]:
        """
        更新角色（创建新版本）
        
        Args:
            db: 数据库会话
            character_id: 角色ID
            character_data: 更新角色的请求数据
            
        Returns:
            Optional[Character]: 新版本的角色对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询旧版本
            old_character = CharacterService.get_character_by_id(db, character_id)
            if not old_character:
                return None

            # 将旧版本标记为删除（软删除）
            from datetime import datetime
            old_character.deleted_at = datetime.utcnow()

            # 处理relationships字段：如果是对象则转换为JSON字符串，如果是字符串则直接使用
            relationships_value = character_data.relationships
            if relationships_value is not None and not isinstance(relationships_value, str):
                relationships_value = json.dumps(relationships_value, ensure_ascii=False)

            # 创建新版本，版本号递增
            new_version = old_character.version + 1
            new_character = Character(
                project_id=old_character.project_id,
                version=new_version,
                name=character_data.name or old_character.name,
                age=character_data.age if character_data.age is not None else old_character.age,
                appearance=character_data.appearance or old_character.appearance,
                personality=character_data.personality or old_character.personality,
                background_story=character_data.background_story or old_character.background_story,
                abilities=character_data.abilities or old_character.abilities,
                growth_arc=character_data.growth_arc or old_character.growth_arc,
                relationships=relationships_value if relationships_value is not None else old_character.relationships,
                others=character_data.others if character_data.others is not None else old_character.others
            )
            
            # 保存到数据库
            db.add(new_character)
            db.commit()
            db.refresh(new_character)
            
            return new_character
        except Exception as e:
            db.rollback()
            raise Exception(f"更新角色失败: {str(e)}")
    
    @staticmethod
    def delete_character(db: Session, character_id: int) -> bool:
        """
        删除角色（软删除）
        
        Args:
            db: 数据库会话
            character_id: 角色ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询角色
            character = CharacterService.get_character_by_id(db, character_id)
            if not character:
                return False
            
            # 执行软删除
            from datetime import datetime
            character.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除角色失败: {str(e)}")
    
    @staticmethod
    def get_characters_by_project(
        db: Session,
        project_id: int,
        query_params: CharacterQueryParams
    ) -> tuple[List[Character], int]:
        """
        获取指定项目的角色列表（支持分页和排序）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            query_params: 查询参数
            
        Returns:
            tuple[List[Character], int]: (角色列表, 总数量)
        """
        # 构建查询
        query = db.query(Character).filter(
            Character.project_id == project_id,
            Character.deleted_at.is_(None)
        )
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(Character, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(Character, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        characters = query.offset(offset).limit(query_params.page_size).all()
        
        return characters, total
    
    @staticmethod
    def character_exists(db: Session, character_id: int) -> bool:
        """
        检查角色是否存在
        
        Args:
            db: 数据库会话
            character_id: 角色ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(Character).filter(
            Character.id == character_id,
            Character.deleted_at.is_(None)
        ).first() is not None