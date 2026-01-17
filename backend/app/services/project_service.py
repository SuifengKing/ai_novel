"""
小说项目管理服务
负责处理小说项目相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc, or_

from app.models.novel_project import NovelProject
from app.schemas.novel_project import NovelProjectCreate, NovelProjectUpdate, NovelProjectQueryParams


class ProjectService:
    """
    小说项目管理服务类
    
    提供小说项目的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    """
    
    @staticmethod
    def create_project(db: Session, project_data: NovelProjectCreate) -> NovelProject:
        """
        创建小说项目
        
        Args:
            db: 数据库会话
            project_data: 创建项目的请求数据
            
        Returns:
            NovelProject: 创建的项目对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 创建项目对象
            project = NovelProject(
                name=project_data.name,
                theme=project_data.theme,
                genre=project_data.genre,
                description=project_data.description
            )
            
            # 保存到数据库
            db.add(project)
            db.commit()
            db.refresh(project)
            
            return project
        except Exception as e:
            db.rollback()
            raise Exception(f"创建项目失败: {str(e)}")
    
    @staticmethod
    def get_project_by_id(db: Session, project_id: int) -> Optional[NovelProject]:
        """
        根据ID获取项目
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            
        Returns:
            Optional[NovelProject]: 项目对象，不存在则返回None
        """
        return db.query(NovelProject).filter(
            NovelProject.id == project_id,
            NovelProject.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_project(db: Session, project_id: int, project_data: NovelProjectUpdate) -> Optional[NovelProject]:
        """
        更新项目
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            project_data: 更新项目的请求数据
            
        Returns:
            Optional[NovelProject]: 更新后的项目对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询项目
            project = ProjectService.get_project_by_id(db, project_id)
            if not project:
                return None
            
            # 更新字段
            update_data = project_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(project, field, value)
            
            # 保存到数据库
            db.commit()
            db.refresh(project)
            
            return project
        except Exception as e:
            db.rollback()
            raise Exception(f"更新项目失败: {str(e)}")
    
    @staticmethod
    def delete_project(db: Session, project_id: int) -> bool:
        """
        删除项目（软删除）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询项目
            project = ProjectService.get_project_by_id(db, project_id)
            if not project:
                return False
            
            # 执行软删除
            from datetime import datetime
            project.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除项目失败: {str(e)}")
    
    @staticmethod
    def get_projects(
        db: Session,
        query_params: NovelProjectQueryParams
    ) -> tuple[List[NovelProject], int]:
        """
        获取项目列表（支持分页和排序）
        
        Args:
            db: 数据库会话
            query_params: 查询参数
            
        Returns:
            tuple[List[NovelProject], int]: (项目列表, 总数量)
        """
        # 构建查询
        query = db.query(NovelProject).filter(NovelProject.deleted_at.is_(None))
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(NovelProject, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(NovelProject, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        projects = query.offset(offset).limit(query_params.page_size).all()
        
        return projects, total
    
    @staticmethod
    def project_exists(db: Session, project_id: int) -> bool:
        """
        检查项目是否存在
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(NovelProject).filter(
            NovelProject.id == project_id,
            NovelProject.deleted_at.is_(None)
        ).first() is not None