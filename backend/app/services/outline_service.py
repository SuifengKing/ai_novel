"""
大纲管理服务
负责处理大纲相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.outline import Outline
from app.schemas.outline import OutlineCreate, OutlineUpdate, OutlineQueryParams


class OutlineService:
    """
    大纲管理服务类
    
    提供大纲的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    支持激活状态管理和结构化数据存储
    """
    
    @staticmethod
    def create_outline(
        db: Session,
        project_id: int,
        outline_data: OutlineCreate
    ) -> Outline:
        """
        创建大纲
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            outline_data: 创建大纲的请求数据
            
        Returns:
            Outline: 创建的大纲对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 如果设置为激活，需要将该项目的其他大纲设置为非激活
            if outline_data.is_active:
                db.query(Outline).filter(
                    Outline.project_id == project_id,
                    Outline.is_active == True,
                    Outline.deleted_at.is_(None)
                ).update({"is_active": False})

            # 创建大纲对象
            outline = Outline(
                project_id=project_id,
                content=outline_data.content,
                is_active=outline_data.is_active
            )

            # 保存到数据库
            db.add(outline)
            db.commit()
            db.refresh(outline)

            return outline
        except Exception as e:
            db.rollback()
            raise Exception(f"创建大纲失败: {str(e)}")
    
    @staticmethod
    def get_outline_by_id(db: Session, outline_id: int) -> Optional[Outline]:
        """
        根据ID获取大纲
        
        Args:
            db: 数据库会话
            outline_id: 大纲ID
            
        Returns:
            Optional[Outline]: 大纲对象，不存在则返回None
        """
        return db.query(Outline).filter(
            Outline.id == outline_id,
            Outline.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_outline(
        db: Session,
        outline_id: int,
        outline_data: OutlineUpdate
    ) -> Optional[Outline]:
        """
        更新大纲
        
        Args:
            db: 数据库会话
            outline_id: 大纲ID
            outline_data: 更新大纲的请求数据
            
        Returns:
            Optional[Outline]: 更新后的大纲对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询大纲
            outline = OutlineService.get_outline_by_id(db, outline_id)
            if not outline:
                return None

            # 如果设置为激活，需要将该项目的其他大纲设置为非激活
            if outline_data.is_active:
                db.query(Outline).filter(
                    Outline.project_id == outline.project_id,
                    Outline.is_active == True,
                    Outline.deleted_at.is_(None),
                    Outline.id != outline_id
                ).update({"is_active": False})

            # 更新字段
            if outline_data.content is not None:
                outline.content = outline_data.content

            if outline_data.is_active is not None:
                outline.is_active = outline_data.is_active

            # 保存到数据库
            db.commit()
            db.refresh(outline)

            return outline
        except Exception as e:
            db.rollback()
            raise Exception(f"更新大纲失败: {str(e)}")
    
    @staticmethod
    def delete_outline(db: Session, outline_id: int) -> bool:
        """
        删除大纲（软删除）
        
        Args:
            db: 数据库会话
            outline_id: 大纲ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询大纲
            outline = OutlineService.get_outline_by_id(db, outline_id)
            if not outline:
                return False
            
            # 执行软删除
            from datetime import datetime
            outline.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除大纲失败: {str(e)}")
    
    @staticmethod
    def get_outlines_by_project(
        db: Session,
        project_id: int,
        query_params: OutlineQueryParams
    ) -> tuple[List[Outline], int]:
        """
        获取指定项目的大纲列表（支持分页和排序）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            query_params: 查询参数
            
        Returns:
            tuple[List[Outline], int]: (大纲列表, 总数量)
        """
        # 构建查询
        query = db.query(Outline).filter(
            Outline.project_id == project_id,
            Outline.deleted_at.is_(None)
        )
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(Outline, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(Outline, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        outlines = query.offset(offset).limit(query_params.page_size).all()
        
        return outlines, total
    
    @staticmethod
    def get_active_outline_by_project(db: Session, project_id: int) -> Optional[Outline]:
        """
        获取指定项目的激活大纲
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            
        Returns:
            Optional[Outline]: 激活的大纲对象，不存在则返回None
        """
        return db.query(Outline).filter(
            Outline.project_id == project_id,
            Outline.is_active == True,
            Outline.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def outline_exists(db: Session, outline_id: int) -> bool:
        """
        检查大纲是否存在
        
        Args:
            db: 数据库会话
            outline_id: 大纲ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(Outline).filter(
            Outline.id == outline_id,
            Outline.deleted_at.is_(None)
        ).first() is not None