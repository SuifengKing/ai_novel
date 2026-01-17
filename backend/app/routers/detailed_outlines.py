"""
细纲管理API路由
提供细纲的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.services.detailed_outline_service import DetailedOutlineService
from app.schemas.detailed_outline import (
    DetailedOutlineCreate,
    DetailedOutlineUpdate,
    DetailedOutlineResponse,
    DetailedOutlineListResponse,
    DetailedOutlineQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects/{project_id}/detailed-outlines",
    response_model=DetailedOutlineResponse,
    summary="创建细纲",
    description="为指定项目创建细纲，包含章节序号和细纲内容"
)
def create_detailed_outline(
    project_id: int,
    detailed_outline_data: DetailedOutlineCreate,
    db: Session = Depends(get_db)
):
    """
    创建细纲
    
    Args:
        project_id: 项目ID
        detailed_outline_data: 创建细纲的请求数据
        db: 数据库会话
        
    Returns:
        创建成功的细纲信息
        
    Raises:
        HTTPException: 项目不存在或创建失败时抛出错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")
    
    try:
        detailed_outline = DetailedOutlineService.create_detailed_outline(db, project_id, detailed_outline_data)
        return success_response(data=detailed_outline, message="创建成功", code=201)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/detailed-outlines/{detailed_outline_id}",
    response_model=DetailedOutlineResponse,
    summary="获取细纲详情",
    description="根据细纲ID获取细纲的详细信息"
)
def get_detailed_outline(
    detailed_outline_id: int,
    db: Session = Depends(get_db)
):
    """
    获取细纲详情
    
    Args:
        detailed_outline_id: 细纲ID
        db: 数据库会话
        
    Returns:
        细纲详细信息
        
    Raises:
        HTTPException: 细纲不存在时抛出404错误
    """
    detailed_outline = DetailedOutlineService.get_detailed_outline_by_id(db, detailed_outline_id)
    if not detailed_outline:
        raise HTTPException(status_code=404, detail="细纲不存在")
    
    return success_response(data=detailed_outline, message="success")


@router.put(
    "/detailed-outlines/{detailed_outline_id}",
    response_model=DetailedOutlineResponse,
    summary="更新细纲",
    description="根据细纲ID更新细纲信息（创建新版本）"
)
def update_detailed_outline(
    detailed_outline_id: int,
    detailed_outline_data: DetailedOutlineUpdate,
    db: Session = Depends(get_db)
):
    """
    更新细纲
    
    Args:
        detailed_outline_id: 细纲ID
        detailed_outline_data: 更新细纲的请求数据
        db: 数据库会话
        
    Returns:
        新版本的细纲信息
        
    Raises:
        HTTPException: 细纲不存在或更新失败时抛出错误
    """
    detailed_outline = DetailedOutlineService.update_detailed_outline(db, detailed_outline_id, detailed_outline_data)
    if not detailed_outline:
        raise HTTPException(status_code=404, detail="细纲不存在")
    
    return success_response(data=detailed_outline, message="更新成功")


@router.get(
    "/projects/{project_id}/detailed-outlines",
    response_model=DetailedOutlineListResponse,
    summary="获取细纲列表",
    description="获取指定项目的细纲列表，支持分页、排序和大纲过滤"
)
def get_detailed_outlines(
    project_id: int,
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("chapter_number", description="排序字段"),
    sort_order: str = Query("asc", regex="^(asc|desc)$", description="排序方向"),
    outline_id: int = Query(None, description="大纲ID过滤"),
    db: Session = Depends(get_db)
):
    """
    获取细纲列表
    
    Args:
        project_id: 项目ID
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        outline_id: 大纲ID过滤
        db: 数据库会话
        
    Returns:
        细纲列表（包含分页信息）
        
    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")
    
    query_params = DetailedOutlineQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        outline_id=outline_id
    )
    
    detailed_outlines, total = DetailedOutlineService.get_detailed_outlines_by_project(db, project_id, query_params)
    total_pages = (total + page_size - 1) // page_size
    
    return success_response(data={
        "items": detailed_outlines,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }, message="success")