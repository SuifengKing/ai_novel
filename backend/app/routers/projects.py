"""
小说项目管理API路由
提供小说项目的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.schemas.novel_project import (
    NovelProjectCreate,
    NovelProjectUpdate,
    NovelProjectResponse,
    NovelProjectListResponse,
    NovelProjectQueryParams
)
from app.utils.response import success_response, error_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects",
    summary="创建小说项目",
    description="创建一个新的小说项目，包含项目名称、主题、类型等信息"
)
def create_project(
    project_data: NovelProjectCreate,
    db: Session = Depends(get_db)
):
    """
    创建小说项目
    
    Args:
        project_data: 创建项目的请求数据
        db: 数据库会话
        
    Returns:
        创建成功的项目信息
        
    Raises:
        HTTPException: 创建失败时抛出400错误
    """
    try:
        project = ProjectService.create_project(db, project_data)
        # 将SQLAlchemy模型转换为Pydantic模型
        project_response = NovelProjectResponse.model_validate(project)
        return Response(
            content=success_response(data=project_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/projects/{project_id}",
    summary="获取项目详情",
    description="根据项目ID获取项目的详细信息"
)
def get_project(
    project_id: int,
    db: Session = Depends(get_db)
):
    """
    获取项目详情
    
    Args:
        project_id: 项目ID
        db: 数据库会话
        
    Returns:
        项目详细信息
        
    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    project = ProjectService.get_project_by_id(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    # 将SQLAlchemy模型转换为Pydantic模型
    project_response = NovelProjectResponse.model_validate(project)
    return success_response(data=project_response, message="获取成功", code=200)


@router.put(
    "/projects/{project_id}",
    summary="更新项目",
    description="根据项目ID更新项目信息"
)
def update_project(
    project_id: int,
    project_data: NovelProjectUpdate,
    db: Session = Depends(get_db)
):
    """
    更新项目
    
    Args:
        project_id: 项目ID
        project_data: 更新项目的请求数据
        db: 数据库会话
        
    Returns:
        更新后的项目信息
        
    Raises:
        HTTPException: 项目不存在时抛出404错误，更新失败时抛出400错误
    """
    project = ProjectService.update_project(db, project_id, project_data)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    # 将SQLAlchemy模型转换为Pydantic模型
    project_response = NovelProjectResponse.model_validate(project)
    return success_response(data=project_response, message="更新成功", code=200)


@router.delete(
    "/projects/{project_id}",
    summary="删除项目",
    description="根据项目ID删除项目（软删除）"
)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db)
):
    """
    删除项目
    
    Args:
        project_id: 项目ID
        db: 数据库会话
        
    Returns:
        删除成功的响应
        
    Raises:
        HTTPException: 项目不存在时抛出404错误，删除失败时抛出400错误
    """
    success = ProjectService.delete_project(db, project_id)
    if not success:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    return success_response(data=None, message="删除成功", code=200)


@router.get(
    "/projects",
    summary="查询项目列表",
    description="获取小说项目列表，支持分页和排序"
)
def get_projects(
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    db: Session = Depends(get_db)
):
    """
    查询项目列表
    
    Args:
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        db: 数据库会话
        
    Returns:
        项目列表（包含分页信息）
    """
    query_params = NovelProjectQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    projects, total = ProjectService.get_projects(db, query_params)
    total_pages = (total + page_size - 1) // page_size
    
    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    project_items = [NovelProjectResponse.model_validate(p) for p in projects]
    
    list_response = NovelProjectListResponse(
        items=project_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )
    
    return success_response(data=list_response, message="获取成功", code=200)