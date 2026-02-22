"""
灵感管理API路由
提供灵感的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.inspiration_service import InspirationService
from app.schemas.inspiration import (
    InspirationCreate,
    InspirationUpdate,
    InspirationFavorite,
    InspirationResponse,
    InspirationListResponse,
    InspirationQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/inspirations",
    summary="创建灵感",
    description="调用AI生成灵感并保存到数据库"
)
def create_inspiration(
    create_data: InspirationCreate,
    db: Session = Depends(get_db)
):
    """
    创建灵感（调用AI生成并保存）
    
    Args:
        create_data: 创建灵感的请求数据
        db: 数据库会话
        
    Returns:
        创建成功的灵感信息
        
    Raises:
        HTTPException: 创建失败时抛出400错误
    """
    try:
        inspiration = InspirationService.create_inspiration(db, create_data)
        # 将SQLAlchemy模型转换为Pydantic模型
        inspiration_response = InspirationResponse.model_validate(inspiration)
        return Response(
            content=success_response(data=inspiration_response, message="灵感生成并保存成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/inspirations",
    summary="查询灵感列表",
    description="获取灵感列表，支持分页、过滤和排序"
)
def get_inspirations(
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    is_favorite: bool = Query(None, description="是否只查询收藏"),
    style: str = Query(None, description="风格过滤"),
    keyword: str = Query(None, description="关键词搜索"),
    db: Session = Depends(get_db)
):
    """
    查询灵感列表
    
    Args:
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        is_favorite: 是否只查询收藏
        style: 风格过滤
        keyword: 关键词搜索
        db: 数据库会话
        
    Returns:
        灵感列表（包含分页信息）
    """
    query_params = InspirationQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        is_favorite=is_favorite,
        style=style,
        keyword=keyword
    )
    
    inspirations, total = InspirationService.get_inspirations(db, query_params)
    total_pages = (total + page_size - 1) // page_size
    
    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    inspiration_items = [InspirationResponse.model_validate(i) for i in inspirations]
    
    list_response = InspirationListResponse(
        items=inspiration_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )
    
    return success_response(data=list_response, message="获取成功", code=200)


@router.get(
    "/inspirations/{inspiration_id}",
    summary="获取灵感详情",
    description="根据ID获取灵感详情"
)
def get_inspiration(
    inspiration_id: int,
    db: Session = Depends(get_db)
):
    """
    获取灵感详情
    
    Args:
        inspiration_id: 灵感ID
        db: 数据库会话
        
    Returns:
        灵感详细信息
        
    Raises:
        HTTPException: 灵感不存在时抛出404错误
    """
    inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
    if not inspiration:
        raise HTTPException(status_code=404, detail="灵感不存在")
    
    # 将SQLAlchemy模型转换为Pydantic模型
    inspiration_response = InspirationResponse.model_validate(inspiration)
    return success_response(data=inspiration_response, message="获取成功", code=200)


@router.put(
    "/inspirations/{inspiration_id}",
    summary="更新灵感",
    description="更新灵感内容"
)
def update_inspiration(
    inspiration_id: int,
    update_data: InspirationUpdate,
    db: Session = Depends(get_db)
):
    """
    更新灵感
    
    Args:
        inspiration_id: 灵感ID
        update_data: 更新数据
        db: 数据库会话
        
    Returns:
        更新后的灵感信息
        
    Raises:
        HTTPException: 灵感不存在时抛出404错误
    """
    try:
        inspiration = InspirationService.update_inspiration(db, inspiration_id, update_data)
        if not inspiration:
            raise HTTPException(status_code=404, detail="灵感不存在")
        
        # 将SQLAlchemy模型转换为Pydantic模型
        inspiration_response = InspirationResponse.model_validate(inspiration)
        return success_response(data=inspiration_response, message="更新成功", code=200)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put(
    "/inspirations/{inspiration_id}/favorite",
    summary="切换收藏状态",
    description="切换灵感的收藏状态"
)
def toggle_favorite(
    inspiration_id: int,
    request_data: InspirationFavorite,
    db: Session = Depends(get_db)
):
    """
    切换收藏状态
    
    Args:
        inspiration_id: 灵感ID
        request_data: 收藏状态请求数据
        db: 数据库会话
        
    Returns:
        更新后的收藏状态
        
    Raises:
        HTTPException: 灵感不存在时抛出404错误
    """
    try:
        inspiration = InspirationService.toggle_favorite(
            db, inspiration_id, request_data.is_favorite
        )
        if not inspiration:
            raise HTTPException(status_code=404, detail="灵感不存在")
        
        return success_response(
            data={"id": inspiration.id, "is_favorite": inspiration.is_favorite},
            message="收藏状态更新成功",
            code=200
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete(
    "/inspirations/{inspiration_id}",
    summary="删除灵感",
    description="删除灵感（软删除）"
)
def delete_inspiration(
    inspiration_id: int,
    db: Session = Depends(get_db)
):
    """
    删除灵感
    
    Args:
        inspiration_id: 灵感ID
        db: 数据库会话
        
    Returns:
        删除成功的响应
        
    Raises:
        HTTPException: 灵感不存在时抛出404错误
    """
    try:
        success = InspirationService.delete_inspiration(db, inspiration_id)
        if not success:
            raise HTTPException(status_code=404, detail="灵感不存在")
        
        return success_response(data=None, message="删除成功", code=200)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
