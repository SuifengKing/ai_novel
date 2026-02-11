"""
章节管理服务
负责处理章节相关的业务逻辑
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.chapter import Chapter
from app.schemas.chapter import ChapterCreate, ChapterUpdate, ChapterQueryParams


class ChapterService:
    """
    章节管理服务类
    
    提供章节的增删改查等业务逻辑
    包括创建、查询、更新、删除和列表查询功能
    支持版本管理和按大纲/细纲过滤
    """
    
    @staticmethod
    def create_chapter(
        db: Session,
        project_id: int,
        chapter_data: ChapterCreate
    ) -> Chapter:
        """
        创建章节
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            chapter_data: 创建章节的请求数据
            
        Returns:
            Chapter: 创建的章节对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 创建章节对象
            chapter = Chapter(
                project_id=project_id,
                outline_id=chapter_data.outline_id,
                detailed_outline_id=chapter_data.detailed_outline_id,
                version=1,  # 初始版本为1
                chapter_number=chapter_data.chapter_number,
                title=chapter_data.title,
                content=chapter_data.content
            )
            
            # 保存到数据库
            db.add(chapter)
            db.commit()
            db.refresh(chapter)
            
            return chapter
        except Exception as e:
            db.rollback()
            raise Exception(f"创建章节失败: {str(e)}")
    
    @staticmethod
    def get_chapter_by_id(db: Session, chapter_id: int) -> Optional[Chapter]:
        """
        根据ID获取章节
        
        Args:
            db: 数据库会话
            chapter_id: 章节ID
            
        Returns:
            Optional[Chapter]: 章节对象，不存在则返回None
        """
        return db.query(Chapter).filter(
            Chapter.id == chapter_id,
            Chapter.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_chapter(
        db: Session,
        chapter_id: int,
        chapter_data: ChapterUpdate
    ) -> Optional[Chapter]:
        """
        更新章节（创建新版本）
        
        Args:
            db: 数据库会话
            chapter_id: 章节ID
            chapter_data: 更新章节的请求数据
            
        Returns:
            Optional[Chapter]: 新版本的章节对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 查询旧版本
            old_chapter = ChapterService.get_chapter_by_id(db, chapter_id)
            if not old_chapter:
                return None
            
            # 将旧版本标记为删除（软删除）
            from datetime import datetime
            old_chapter.deleted_at = datetime.utcnow()
            
            # 创建新版本，版本号递增
            new_version = old_chapter.version + 1
            new_chapter = Chapter(
                project_id=old_chapter.project_id,
                outline_id=chapter_data.outline_id or old_chapter.outline_id,
                detailed_outline_id=chapter_data.detailed_outline_id or old_chapter.detailed_outline_id,
                version=new_version,
                chapter_number=chapter_data.chapter_number or old_chapter.chapter_number,
                title=chapter_data.title or old_chapter.title,
                content=chapter_data.content or old_chapter.content
            )
            
            # 保存到数据库
            db.add(new_chapter)
            db.commit()
            db.refresh(new_chapter)
            
            return new_chapter
        except Exception as e:
            db.rollback()
            raise Exception(f"更新章节失败: {str(e)}")
    
    @staticmethod
    def delete_chapter(db: Session, chapter_id: int) -> bool:
        """
        删除章节（软删除）
        
        Args:
            db: 数据库会话
            chapter_id: 章节ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            # 查询章节
            chapter = ChapterService.get_chapter_by_id(db, chapter_id)
            if not chapter:
                return False
            
            # 执行软删除
            from datetime import datetime
            chapter.deleted_at = datetime.utcnow()
            
            # 保存到数据库
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除章节失败: {str(e)}")
    
    @staticmethod
    def get_chapters_by_project(
        db: Session,
        project_id: int,
        query_params: ChapterQueryParams
    ) -> tuple[List[Chapter], int]:
        """
        获取指定项目的章节列表（支持分页、排序和大纲/细纲过滤）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            query_params: 查询参数
            
        Returns:
            tuple[List[Chapter], int]: (章节列表, 总数量)
        """
        # 构建查询
        query = db.query(Chapter).filter(
            Chapter.project_id == project_id,
            Chapter.deleted_at.is_(None)
        )
        
        # 按大纲ID过滤
        if query_params.outline_id:
            query = query.filter(Chapter.outline_id == query_params.outline_id)
        
        # 按细纲ID过滤
        if query_params.detailed_outline_id:
            query = query.filter(Chapter.detailed_outline_id == query_params.detailed_outline_id)
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(Chapter, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(Chapter, query_params.sort_by)))
        
        # 获取总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        chapters = query.offset(offset).limit(query_params.page_size).all()
        
        return chapters, total
    
    @staticmethod
    def chapter_exists(db: Session, chapter_id: int) -> bool:
        """
        检查章节是否存在
        
        Args:
            db: 数据库会话
            chapter_id: 章节ID
            
        Returns:
            bool: 存在返回True，不存在返回False
        """
        return db.query(Chapter).filter(
            Chapter.id == chapter_id,
            Chapter.deleted_at.is_(None)
        ).first() is not None

    @staticmethod
    def get_previous_chapters_by_number_range(
        db: Session,
        project_id: int,
        chapter_number: int,
        context_chapter_count: int
    ) -> List[Chapter]:
        """
        根据章节序号范围查询前几章（用于AI生成章节时的上下文）
        
        Args:
            db: 数据库会话
            project_id: 项目ID
            chapter_number: 当前要生成的章节序号
            context_chapter_count: 需要获取的前几章数量
            
        Returns:
            List[Chapter]: 前几章列表，按章节序号升序排列
        """
        from sqlalchemy import and_

        if context_chapter_count <= 0:
            return []

        # 计算需要查询的章节序号范围：从 max(1, chapter_number - context_chapter_count) 到 chapter_number - 1
        start_chapter = max(1, chapter_number - context_chapter_count)
        end_chapter = chapter_number - 1

        if end_chapter < start_chapter:
            return []

        # 查询指定范围内的章节，按章节序号升序排列
        previous_chapters = db.query(Chapter).filter(
            and_(
                Chapter.project_id == project_id,
                Chapter.chapter_number >= start_chapter,
                Chapter.chapter_number <= end_chapter,
                Chapter.deleted_at.is_(None)
            )
        ).order_by(Chapter.chapter_number).all()

        return previous_chapters