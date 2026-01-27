"""
细纲管理服务
负责处理细纲相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.detailed_outline import DetailedOutline
from app.schemas.detailed_outline import DetailedOutlineCreate, DetailedOutlineUpdate, DetailedOutlineQueryParams


class DetailedOutlineService:
    """
    细纲管理服务类
    
    提供细纲的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    支持版本管理和按大纲过滤
    """
    
    @staticmethod
    def create_detailed_outline(
        db: Session,
        project_id: int,
        detailed_outline_data: DetailedOutlineCreate
    ) -> DetailedOutline:
        """
        创建细纲
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            detailed_outline_data: 创建细纲的请求数据
            
        Returns:
            DetailedOutline: 创建的细纲对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 创建细纲对象
            detailed_outline = DetailedOutline(
                project_id=project_id,
                outline_id=detailed_outline_data.outline_id,
                version=1,  # 初始版本为1
                chapter_number=detailed_outline_data.chapter_number,
                content=detailed_outline_data.content
            )
            
            # 保存到数据库
            db.add(detailed_outline)
            db.commit()
            db.refresh(detailed_outline)
            
            return detailed_outline
        except Exception as e:
            db.rollback()
            raise Exception(f"创建细纲失败: {str(e)}")
    
    @staticmethod
    def get_detailed_outline_by_id(db: Session, detailed_outline_id: int) -> Optional[DetailedOutline]:
        """
        根据ID获取细纲

        Args:
            db: 数据库会话
            detailed_outline_id: 细纲ID

        Returns:
            Optional[DetailedOutline]: 细纲对象，不存在则返回None
        """
        return db.query(DetailedOutline).filter(
            DetailedOutline.id == detailed_outline_id,
            DetailedOutline.deleted_at.is_(None)
        ).first()

    @staticmethod
    def get_detailed_outline_by_chapter_number(db: Session, project_id: int, chapter_number: int) -> Optional[DetailedOutline]:
        """
        根据章节序号获取细纲

        Args:
            db: 数据库会话
            project_id: 项目ID
            chapter_number: 章节序号

        Returns:
            Optional[DetailedOutline]: 细纲对象，不存在则返回None
        """
        return db.query(DetailedOutline).filter(
            DetailedOutline.project_id == project_id,
            DetailedOutline.chapter_number == chapter_number,
            DetailedOutline.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_detailed_outline(
        db: Session,
        detailed_outline_id: int,
        detailed_outline_data: DetailedOutlineUpdate
    ) -> Optional[DetailedOutline]:
        """
        更新细纲（创建新版本）
        
        Args:
            db: 数据库会话
            detailed_outline_id: 细纲ID
            detailed_outline_data: 更新细纲的请求数据
            
        Returns:
            Optional[DetailedOutline]: 新版本的细纲对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询旧版本
            old_detailed_outline = DetailedOutlineService.get_detailed_outline_by_id(db, detailed_outline_id)
            if not old_detailed_outline:
                return None
            
            # 将旧版本标记为删除（软删除）
            from datetime import datetime
            old_detailed_outline.deleted_at = datetime.utcnow()
            
            # 创建新版本，版本号递增
            new_version = old_detailed_outline.version + 1
            new_detailed_outline = DetailedOutline(
                project_id=old_detailed_outline.project_id,
                outline_id=detailed_outline_data.outline_id or old_detailed_outline.outline_id,
                version=new_version,
                chapter_number=detailed_outline_data.chapter_number or old_detailed_outline.chapter_number,
                content=detailed_outline_data.content or old_detailed_outline.content
            )
            
            # 保存到数据库
            db.add(new_detailed_outline)
            db.commit()
            db.refresh(new_detailed_outline)
            
            return new_detailed_outline
        except Exception as e:
            db.rollback()
            raise Exception(f"更新细纲失败: {str(e)}")
    
    @staticmethod
    def delete_detailed_outline(db: Session, detailed_outline_id: int) -> bool:
        """
        删除细纲（软删除）
        
        Args:
            db: 数据库会话
            detailed_outline_id: 细纲ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询细纲
            detailed_outline = DetailedOutlineService.get_detailed_outline_by_id(db, detailed_outline_id)
            if not detailed_outline:
                return False
            
            # 执行软删除
            from datetime import datetime
            detailed_outline.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除细纲失败: {str(e)}")
    
    @staticmethod
    def get_detailed_outlines_by_project(
        db: Session,
        project_id: int,
        query_params: DetailedOutlineQueryParams
    ) -> tuple[List[DetailedOutline], int]:
        """
        获取指定项目的细纲列表（支持分页、排序和大纲过滤）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            query_params: 查询参数
            
        Returns:
            tuple[List[DetailedOutline], int]: (细纲列表, 总数量)
        """
        # 构建查询
        query = db.query(DetailedOutline).filter(
            DetailedOutline.project_id == project_id,
            DetailedOutline.deleted_at.is_(None)
        )
        
        # 按大纲ID过滤
        if query_params.outline_id:
            query = query.filter(DetailedOutline.outline_id == query_params.outline_id)
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(DetailedOutline, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(DetailedOutline, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        detailed_outlines = query.offset(offset).limit(query_params.page_size).all()
        
        return detailed_outlines, total
    
    @staticmethod
    def detailed_outline_exists(db: Session, detailed_outline_id: int) -> bool:
        """
        检查细纲是否存在
        
        Args:
            db: 数据库会话
            detailed_outline_id: 细纲ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(DetailedOutline).filter(
            DetailedOutline.id == detailed_outline_id,
            DetailedOutline.deleted_at.is_(None)
        ).first() is not None