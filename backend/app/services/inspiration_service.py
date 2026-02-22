"""
灵感管理服务
负责处理灵感相关的业务逻辑
"""

from typing import Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc, or_

from app.models.inspiration import Inspiration
from app.schemas.inspiration import (
    InspirationCreate,
    InspirationUpdate,
    InspirationQueryParams
)


class InspirationService:
    """
    灵感管理服务类
    
    提供灵感的增删改查等业务逻辑
    包括创建、查询、更新、删除、收藏切换和列表查询功能
    """
    
    @staticmethod
    def create_inspiration(
        db: Session,
        create_data: InspirationCreate
    ) -> Inspiration:
        """
        创建灵感（调用AI生成并保存）
        
        Args:
            db: 数据库会话
            create_data: 创建灵感的请求数据
            
        Returns:
            Inspiration: 创建的灵感对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 调用AI服务生成灵感内容
            from app.services.ai_service import AIService
            content = AIService.generate_inspirations(
                db=db,
                api_config_id=create_data.api_config_id,
                custom_prompt=create_data.custom_prompt,
                count=create_data.count,
                model_name=create_data.model_name or "gpt-3.5-turbo"
            )
            
            # 生成标题（如果未提供）
            title = create_data.title
            if not title:
                title_parts = []
                if create_data.style:
                    title_parts.append(f"{create_data.style}风格灵感")
                if create_data.keywords and len(create_data.keywords) > 0:
                    title_parts.append("、".join(create_data.keywords[:3]))
                title = " - ".join(title_parts) if title_parts else f"灵感创作 {datetime.now().strftime('%Y%m%d')}"
            
            # 创建灵感对象
            inspiration = Inspiration(
                title=title,
                content=content,
                keywords=create_data.keywords,
                style=create_data.style,
                custom_prompt=create_data.custom_prompt,
                api_config_id=create_data.api_config_id,
                model_name=create_data.model_name,
                is_favorite=False
            )
            
            # 保存到数据库
            db.add(inspiration)
            db.commit()
            db.refresh(inspiration)
            
            return inspiration
        except Exception as e:
            db.rollback()
            raise Exception(f"创建灵感失败: {str(e)}")
    
    @staticmethod
    def get_inspiration_by_id(db: Session, inspiration_id: int) -> Optional[Inspiration]:
        """
        根据ID获取灵感
        
        Args:
            db: 数据库会话
            inspiration_id: 灵感ID
            
        Returns:
            Optional[Inspiration]: 灵感对象，不存在则返回None
        """
        return db.query(Inspiration).filter(
            Inspiration.id == inspiration_id,
            Inspiration.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def get_inspirations(
        db: Session,
        query_params: InspirationQueryParams
    ) -> tuple[List[Inspiration], int]:
        """
        获取灵感列表（支持分页、过滤和排序）
        
        Args:
            db: 数据库会话
            query_params: 查询参数
            
        Returns:
            tuple[List[Inspiration], int]: (灵感列表, 总数量)
        """
        # 构建查询（排除已删除的）
        query = db.query(Inspiration).filter(Inspiration.deleted_at.is_(None))
        
        # 收藏状态过滤
        if query_params.is_favorite is not None:
            query = query.filter(Inspiration.is_favorite == query_params.is_favorite)
        
        # 风格过滤
        if query_params.style:
            query = query.filter(Inspiration.style == query_params.style)
        
        # 关键词搜索（标题或内容）
        if query_params.keyword:
            keyword_pattern = f"%{query_params.keyword}%"
            query = query.filter(
                or_(
                    Inspiration.title.ilike(keyword_pattern),
                    Inspiration.content.ilike(keyword_pattern)
                )
            )
        
        # 排序
        order_func = desc if query_params.sort_order == "desc" else asc
        query = query.order_by(order_func(getattr(Inspiration, query_params.sort_by)))
        
        # 统计总数
        total = query.count()
        
        # 分页
        offset = (query_params.page - 1) * query_params.page_size
        inspirations = query.offset(offset).limit(query_params.page_size).all()
        
        return inspirations, total
    
    @staticmethod
    def update_inspiration(
        db: Session,
        inspiration_id: int,
        update_data: InspirationUpdate
    ) -> Optional[Inspiration]:
        """
        更新灵感
        
        Args:
            db: 数据库会话
            inspiration_id: 灵感ID
            update_data: 更新数据
            
        Returns:
            Optional[Inspiration]: 更新后的灵感对象
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
            if not inspiration:
                return None
            
            update_dict = update_data.model_dump(exclude_unset=True)
            for key, value in update_dict.items():
                setattr(inspiration, key, value)
            
            db.commit()
            db.refresh(inspiration)
            return inspiration
        except Exception as e:
            db.rollback()
            raise Exception(f"更新灵感失败: {str(e)}")
    
    @staticmethod
    def toggle_favorite(
        db: Session,
        inspiration_id: int,
        is_favorite: bool
    ) -> Optional[Inspiration]:
        """
        切换收藏状态
        
        Args:
            db: 数据库会话
            inspiration_id: 灵感ID
            is_favorite: 是否收藏
            
        Returns:
            Optional[Inspiration]: 更新后的灵感对象
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
            if not inspiration:
                return None
            
            inspiration.is_favorite = is_favorite
            db.commit()
            db.refresh(inspiration)
            return inspiration
        except Exception as e:
            db.rollback()
            raise Exception(f"切换收藏状态失败: {str(e)}")
    
    @staticmethod
    def delete_inspiration(db: Session, inspiration_id: int) -> bool:
        """
        删除灵感（软删除）
        
        Args:
            db: 数据库会话
            inspiration_id: 灵感ID
            
        Returns:
            bool: 删除成功返回True，不存在返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
            if not inspiration:
                return False
            
            inspiration.deleted_at = datetime.utcnow()
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除灵感失败: {str(e)}")
