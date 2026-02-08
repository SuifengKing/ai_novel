"""
场景库管理服务
负责处理场景相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.scene import Scene
from app.schemas.scene import SceneCreate, SceneUpdate, SceneQueryParams


class SceneService:
    """
    场景库管理服务类
    
    提供场景的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    支持版本管理和按类型过滤
    """
    
    @staticmethod
    def create_scene(
        db: Session,
        project_id: int,
        scene_data: SceneCreate
    ) -> Scene:
        """
        创建场景
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            scene_data: 创建场景的请求数据
            
        Returns:
            Scene: 创建的场景对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 创建场景对象
            scene = Scene(
                project_id=project_id,
                version=1,  # 初始版本为1
                name=scene_data.name,
                description=scene_data.description,
                scene_type=scene_data.scene_type,
                others=scene_data.others
            )
            
            # 保存到数据库
            db.add(scene)
            db.commit()
            db.refresh(scene)
            
            return scene
        except Exception as e:
            db.rollback()
            raise Exception(f"创建场景失败: {str(e)}")
    
    @staticmethod
    def get_scene_by_id(db: Session, scene_id: int) -> Optional[Scene]:
        """
        根据ID获取场景
        
        Args:
            db: 数据库会话
            scene_id: 场景ID
            
        Returns:
            Optional[Scene]: 场景对象，不存在则返回None
        """
        return db.query(Scene).filter(
            Scene.id == scene_id,
            Scene.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_scene(
        db: Session,
        scene_id: int,
        scene_data: SceneUpdate
    ) -> Optional[Scene]:
        """
        更新场景（创建新版本）
        
        Args:
            db: 数据库会话
            scene_id: 场景ID
            scene_data: 更新场景的请求数据
            
        Returns:
            Optional[Scene]: 新版本的场景对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询旧版本
            old_scene = SceneService.get_scene_by_id(db, scene_id)
            if not old_scene:
                return None
            
            # 将旧版本标记为删除（软删除）
            from datetime import datetime
            old_scene.deleted_at = datetime.utcnow()
            
            # 创建新版本，版本号递增
            new_version = old_scene.version + 1
            new_scene = Scene(
                project_id=old_scene.project_id,
                version=new_version,
                name=scene_data.name or old_scene.name,
                description=scene_data.description or old_scene.description,
                scene_type=scene_data.scene_type or old_scene.scene_type,
                others=scene_data.others if scene_data.others is not None else old_scene.others
            )
            
            # 保存到数据库
            db.add(new_scene)
            db.commit()
            db.refresh(new_scene)
            
            return new_scene
        except Exception as e:
            db.rollback()
            raise Exception(f"更新场景失败: {str(e)}")
    
    @staticmethod
    def delete_scene(db: Session, scene_id: int) -> bool:
        """
        删除场景（软删除）
        
        Args:
            db: 数据库会话
            scene_id: 场景ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询场景
            scene = SceneService.get_scene_by_id(db, scene_id)
            if not scene:
                return False
            
            # 执行软删除
            from datetime import datetime
            scene.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除场景失败: {str(e)}")
    
    @staticmethod
    def get_scenes_by_project(
        db: Session,
        project_id: int,
        query_params: SceneQueryParams
    ) -> tuple[List[Scene], int]:
        """
        获取指定项目的场景列表（支持分页、排序和类型过滤）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            query_params: 查询参数
            
        Returns:
            tuple[List[Scene], int]: (场景列表, 总数量)
        """
        # 构建查询
        query = db.query(Scene).filter(
            Scene.project_id == project_id,
            Scene.deleted_at.is_(None)
        )
        
        # 按类型过滤
        if query_params.scene_type:
            query = query.filter(Scene.scene_type == query_params.scene_type)
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(Scene, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(Scene, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        scenes = query.offset(offset).limit(query_params.page_size).all()
        
        return scenes, total
    
    @staticmethod
    def scene_exists(db: Session, scene_id: int) -> bool:
        """
        检查场景是否存在
        
        Args:
            db: 数据库会话
            scene_id: 场景ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(Scene).filter(
            Scene.id == scene_id,
            Scene.deleted_at.is_(None)
        ).first() is not None