"""
世界观管理服务
负责处理世界观相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.worldview import Worldview
from app.schemas.worldview import WorldviewCreate, WorldviewUpdate, WorldviewQueryParams


class WorldviewService:
    """
    世界观管理服务类
    
    提供世界观的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    支持版本管理和激活状态管理
    """
    
    @staticmethod
    def create_worldview(
        db: Session,
        project_id: int,
        worldview_data: WorldviewCreate
    ) -> Worldview:
        """
        创建世界观
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            worldview_data: 创建世界观的请求数据
            
        Returns:
            Worldview: 创建的世界观对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 如果设置为激活，需要将该项目的其他世界观设置为非激活
            if worldview_data.is_active:
                db.query(Worldview).filter(
                    Worldview.project_id == project_id,
                    Worldview.is_active == True,
                    Worldview.deleted_at.is_(None)
                ).update({"is_active": False})
            
            # 创建世界观对象
            worldview = Worldview(
                project_id=project_id,
                version=1,  # 初始版本为1
                era_background=worldview_data.era_background,
                geography=worldview_data.geography,
                social_structure=worldview_data.social_structure,
                culture_customs=worldview_data.culture_customs,
                internal_rules=worldview_data.internal_rules,
                others=worldview_data.others,
                is_active=worldview_data.is_active
            )
            
            # 保存到数据库
            db.add(worldview)
            db.commit()
            db.refresh(worldview)
            
            return worldview
        except Exception as e:
            db.rollback()
            raise Exception(f"创建世界观失败: {str(e)}")
    
    @staticmethod
    def get_worldview_by_id(db: Session, worldview_id: int) -> Optional[Worldview]:
        """
        根据ID获取世界观
        
        Args:
            db: 数据库会话
            worldview_id: 世界观ID
            
        Returns:
            Optional[Worldview]: 世界观对象，不存在则返回None
        """
        return db.query(Worldview).filter(
            Worldview.id == worldview_id,
            Worldview.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def get_active_worldview_by_project(db: Session, project_id: int) -> Optional[Worldview]:
        """
        根据项目ID获取激活的世界观
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            
        Returns:
            Optional[Worldview]: 激活的世界观对象，不存在则返回None
        """
        return db.query(Worldview).filter(
            Worldview.project_id == project_id,
            Worldview.is_active == True,
            Worldview.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_worldview(
        db: Session,
        worldview_id: int,
        worldview_data: WorldviewUpdate
    ) -> Optional[Worldview]:
        """
        更新世界观（创建新版本）
        
        Args:
            db: 数据库会话
            worldview_id: 世界观ID
            worldview_data: 更新世界观的请求数据
            
        Returns:
            Optional[Worldview]: 新版本的世界观对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询旧版本
            old_worldview = WorldviewService.get_worldview_by_id(db, worldview_id)
            if not old_worldview:
                return None
            
            # 将旧版本标记为删除（软删除）
            from datetime import datetime
            old_worldview.deleted_at = datetime.utcnow()
            
            # 如果设置为激活，需要将该项目的其他世界观设置为非激活
            if worldview_data.is_active:
                db.query(Worldview).filter(
                    Worldview.project_id == old_worldview.project_id,
                    Worldview.is_active == True,
                    Worldview.deleted_at.is_(None)
                ).update({"is_active": False})
            
            # 创建新版本，版本号递增
            new_version = old_worldview.version + 1
            new_worldview = Worldview(
                project_id=old_worldview.project_id,
                version=new_version,
                era_background=worldview_data.era_background or old_worldview.era_background,
                geography=worldview_data.geography or old_worldview.geography,
                social_structure=worldview_data.social_structure or old_worldview.social_structure,
                culture_customs=worldview_data.culture_customs or old_worldview.culture_customs,
                internal_rules=worldview_data.internal_rules or old_worldview.internal_rules,
                others=worldview_data.others if worldview_data.others is not None else old_worldview.others,
                is_active=worldview_data.is_active if worldview_data.is_active is not None else old_worldview.is_active
            )
            
            # 保存到数据库
            db.add(new_worldview)
            db.commit()
            db.refresh(new_worldview)
            
            return new_worldview
        except Exception as e:
            db.rollback()
            raise Exception(f"更新世界观失败: {str(e)}")
    
    @staticmethod
    def delete_worldview(db: Session, worldview_id: int) -> bool:
        """
        删除世界观（软删除）
        
        Args:
            db: 数据库会话
            worldview_id: 世界观ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询世界观
            worldview = WorldviewService.get_worldview_by_id(db, worldview_id)
            if not worldview:
                return False
            
            # 执行软删除
            from datetime import datetime
            worldview.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除世界观失败: {str(e)}")
    
    @staticmethod
    def get_worldviews_by_project(
        db: Session,
        project_id: int,
        query_params: WorldviewQueryParams
    ) -> tuple[List[Worldview], int]:
        """
        获取指定项目的世界观列表（支持分页和排序）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            query_params: 查询参数
            
        Returns:
            tuple[List[Worldview], int]: (世界观列表, 总数量)
        """
        # 构建查询
        query = db.query(Worldview).filter(
            Worldview.project_id == project_id,
            Worldview.deleted_at.is_(None)
        )
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(Worldview, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(Worldview, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        worldviews = query.offset(offset).limit(query_params.page_size).all()
        
        return worldviews, total
    
    @staticmethod
    def worldview_exists(db: Session, worldview_id: int) -> bool:
        """
        检查世界观是否存在
        
        Args:
            db: 数据库会话
            worldview_id: 世界观ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(Worldview).filter(
            Worldview.id == worldview_id,
            Worldview.deleted_at.is_(None)
        ).first() is not None