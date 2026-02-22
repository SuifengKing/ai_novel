# 灵感生成器持久化功能 - 技术方案实现文档

## 1. 文档概述

### 1.1 文档目的
本文档详细描述灵感生成器持久化功能的技术实现方案，包括数据库设计、API接口定义、服务层实现、前端改造等内容。

### 1.2 修改背景
当前灵感生成器功能存在以下问题：
- 前端收藏功能仅使用 `useState` 存储在内存中，页面刷新后收藏内容丢失
- 生成的灵感无法持久化保存，无法复用
- 缺少灵感的增删改查功能

### 1.3 修改目标
1. 新增灵感数据表，支持灵感持久化存储
2. 提供灵感的完整CRUD接口
3. 支持收藏功能持久化
4. 前端页面改造，支持数据持久化

---

## 2. 数据库设计

### 2.1 新增灵感表 (inspirations)

```sql
CREATE TABLE inspirations (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL COMMENT '灵感标题',
    content TEXT NOT NULL COMMENT '灵感内容（Markdown格式）',
    keywords JSONB COMMENT '关键词列表（JSON数组）',
    style VARCHAR(100) COMMENT '风格（可选，支持预设或用户自定义）',
    custom_prompt TEXT COMMENT '自定义提示词',
    api_config_id INTEGER COMMENT '使用的AI配置ID',
    model_name VARCHAR(100) COMMENT '使用的模型名称',
    is_favorite BOOLEAN NOT NULL DEFAULT FALSE COMMENT '是否收藏',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_inspirations_is_favorite ON inspirations(is_favorite);
CREATE INDEX idx_inspirations_created_at ON inspirations(created_at);
CREATE INDEX idx_inspirations_deleted_at ON inspirations(deleted_at);
CREATE INDEX idx_inspirations_style ON inspirations(style);
```

### 2.2 字段说明

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| id | SERIAL | 是 | 主键，自增 |
| title | VARCHAR(255) | 是 | 灵感标题 |
| content | TEXT | 是 | 灵感内容，Markdown格式 |
| keywords | JSONB | 否 | 关键词列表，JSON数组格式，如 `["冒险", "魔法"]` |
| style | VARCHAR(100) | 否 | 风格（可选，支持预设或用户自定义输入，如：创意、悬疑、浪漫、科幻、奇幻、现实、历史等） |
| custom_prompt | TEXT | 否 | 用户输入的自定义提示词 |
| api_config_id | INTEGER | 否 | 使用的AI配置ID |
| model_name | VARCHAR(100) | 否 | 使用的模型名称 |
| is_favorite | BOOLEAN | 是 | 是否收藏，默认false |
| created_at | TIMESTAMP | 是 | 创建时间 |
| updated_at | TIMESTAMP | 是 | 更新时间 |
| deleted_at | TIMESTAMP | 否 | 删除时间，软删除标记 |

### 2.3 风格字段设计说明

**风格字段特点**：
- **可选字段**：用户可以不选择风格，直接生成灵感
- **支持自定义**：用户可以输入任意风格名称，不限于预设选项
- **预设风格列表**（前端提供，仅供参考）：
  - 创意 💡
  - 悬疑 🔍
  - 浪漫 💕
  - 科幻 🚀
  - 奇幻 🌟
  - 现实 🏙️
  - 历史 📜
  - 搞笑 😄
  - 恐怖 👻
  - 热血 🔥

### 2.4 其他设计说明

1. **独立表设计**：灵感作为独立的创作素材，不依赖于项目，因此不设置 `project_id` 字段
2. **JSONB存储关键词**：使用JSONB类型存储关键词数组，便于后续搜索和过滤
3. **软删除**：使用 `deleted_at` 字段实现软删除，保留用户数据
4. **收藏标记**：`is_favorite` 字段标记是否收藏，方便快速筛选
5. **风格扩展**：`style` 字段长度设为100，支持用户输入较长的自定义风格描述

---

## 3. API接口设计

### 3.1 创建灵感（生成并保存）

**接口路径**: `POST /api/v1/inspirations`

**请求参数**:
```json
{
    "api_config_id": 1,
    "custom_prompt": "风格：创意\n关键词：冒险、魔法\n\n请根据以上信息，生成5个富有创意的故事灵感。",
    "count": 5,
    "model_name": "gpt-3.5-turbo",
    "keywords": ["冒险", "魔法"],
    "style": "创意",
    "title": "创意风格灵感 - 冒险、魔法"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "灵感生成并保存成功",
    "data": {
        "id": 1,
        "title": "创意风格灵感 - 冒险、魔法",
        "content": "# 灵感一：...",
        "keywords": ["冒险", "魔法"],
        "style": "创意",
        "custom_prompt": "风格：创意\n关键词：冒险、魔法",
        "api_config_id": 1,
        "model_name": "gpt-3.5-turbo",
        "is_favorite": false,
        "created_at": "2026-02-22T10:00:00Z",
        "updated_at": "2026-02-22T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证请求参数
2. 调用AI服务生成灵感内容
3. 创建Inspiration对象并保存到数据库
4. 返回创建的灵感信息

---

### 3.2 获取灵感列表

**接口路径**: `GET /api/v1/inspirations`

**查询参数**:
```
page: 1                           # 页码，默认1
page_size: 20                     # 每页数量，默认20，最大100
sort_by: created_at               # 排序字段，默认created_at
sort_order: desc                  # 排序方向，默认desc
is_favorite: true                 # 可选，过滤是否收藏
style: 创意                       # 可选，过滤风格
keyword: 冒险                     # 可选，搜索关键词
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "title": "创意风格灵感 - 冒险、魔法",
                "content": "# 灵感一：...",
                "keywords": ["冒险", "魔法"],
                "style": "创意",
                "is_favorite": true,
                "created_at": "2026-02-22T10:00:00Z",
                "updated_at": "2026-02-22T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 解析查询参数
2. 从数据库查询灵感列表（排除已删除的）
3. 应用过滤条件（收藏状态、风格、关键词搜索）
4. 应用排序和分页
5. 返回分页结果

---

### 3.3 获取灵感详情

**接口路径**: `GET /api/v1/inspirations/{inspiration_id}`

**路径参数**:
- `inspiration_id`: 灵感ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "title": "创意风格灵感 - 冒险、魔法",
        "content": "# 灵感一：...",
        "keywords": ["冒险", "魔法"],
        "style": "创意",
        "custom_prompt": "风格：创意\n关键词：冒险、魔法",
        "api_config_id": 1,
        "model_name": "gpt-3.5-turbo",
        "is_favorite": true,
        "created_at": "2026-02-22T10:00:00Z",
        "updated_at": "2026-02-22T10:00:00Z"
    }
}
```

---

### 3.4 更新灵感

**接口路径**: `PUT /api/v1/inspirations/{inspiration_id}`

**路径参数**:
- `inspiration_id`: 灵感ID

**请求参数**:
```json
{
    "title": "创意风格灵感 - 冒险、魔法（修改版）",
    "content": "# 修改后的内容...",
    "keywords": ["冒险", "魔法", "友情"],
    "style": "奇幻"
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "title": "创意风格灵感 - 冒险、魔法（修改版）",
        "content": "# 修改后的内容...",
        "keywords": ["冒险", "魔法", "友情"],
        "style": "奇幻",
        "is_favorite": true,
        "updated_at": "2026-02-22T10:30:00Z"
    }
}
```

---

### 3.5 切换收藏状态

**接口路径**: `PUT /api/v1/inspirations/{inspiration_id}/favorite`

**路径参数**:
- `inspiration_id`: 灵感ID

**请求参数**:
```json
{
    "is_favorite": true
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "收藏状态更新成功",
    "data": {
        "id": 1,
        "is_favorite": true
    }
}
```

---

### 3.6 删除灵感

**接口路径**: `DELETE /api/v1/inspirations/{inspiration_id}`

**路径参数**:
- `inspiration_id`: 灵感ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证灵感ID是否存在
2. 执行软删除（设置deleted_at）
3. 返回成功

---

## 4. 后端实现

### 4.1 Model层

新增文件 `backend/app/models/inspiration.py`:

```python
"""
灵感模型
用于存储用户生成和收藏的灵感内容
"""

from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Index
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from app.database import Base


class Inspiration(Base):
    """
    灵感模型
    
    用于存储用户生成和收藏的灵感内容
    支持关键词、风格、收藏状态等属性
    """
    
    __tablename__ = "inspirations"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="灵感ID")
    
    # 基本信息
    title = Column(String(255), nullable=False, comment="灵感标题")
    content = Column(Text, nullable=False, comment="灵感内容（Markdown格式）")
    keywords = Column(JSONB, comment="关键词列表（JSON数组）")
    style = Column(String(100), comment="风格（可选，支持预设或用户自定义）")
    custom_prompt = Column(Text, comment="自定义提示词")
    
    # AI配置信息
    api_config_id = Column(Integer, comment="使用的AI配置ID")
    model_name = Column(String(100), comment="使用的模型名称")
    
    # 状态
    is_favorite = Column(Boolean, nullable=False, default=False, comment="是否收藏")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_inspirations_is_favorite', 'is_favorite'),
        Index('idx_inspirations_created_at', 'created_at'),
        Index('idx_inspirations_deleted_at', 'deleted_at'),
        Index('idx_inspirations_style', 'style'),
        {'comment': '灵感表'}
    )
```

### 4.2 Schema层

新增文件 `backend/app/schemas/inspiration.py`:

```python
"""
灵感相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, List, Any
from pydantic import BaseModel, Field


class InspirationCreate(BaseModel):
    """
    创建灵感请求模型
    
    用于生成并保存灵感
    """
    api_config_id: int = Field(..., description="AI配置ID")
    custom_prompt: str = Field(..., min_length=1, description="自定义提示词")
    count: int = Field(3, ge=1, le=10, description="生成数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    style: Optional[str] = Field(None, max_length=100, description="风格（可选，支持预设或用户自定义输入）")
    title: Optional[str] = Field(None, description="灵感标题")


class InspirationUpdate(BaseModel):
    """
    更新灵感请求模型
    """
    title: Optional[str] = Field(None, description="灵感标题")
    content: Optional[str] = Field(None, description="灵感内容")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    style: Optional[str] = Field(None, max_length=100, description="风格（可选，支持预设或用户自定义输入）")


class InspirationFavorite(BaseModel):
    """
    切换收藏状态请求模型
    """
    is_favorite: bool = Field(..., description="是否收藏")


class InspirationResponse(BaseModel):
    """
    灵感响应模型
    """
    id: int = Field(..., description="灵感ID")
    title: str = Field(..., description="灵感标题")
    content: str = Field(..., description="灵感内容")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    style: Optional[str] = Field(None, description="风格")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
    api_config_id: Optional[int] = Field(None, description="AI配置ID")
    model_name: Optional[str] = Field(None, description="模型名称")
    is_favorite: bool = Field(..., description="是否收藏")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class InspirationListResponse(BaseModel):
    """
    灵感列表响应模型
    """
    items: List[InspirationResponse] = Field(..., description="灵感列表")
    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class InspirationQueryParams(BaseModel):
    """
    灵感查询参数模型
    """
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(20, ge=1, le=100, description="每页数量")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", description="排序方向")
    is_favorite: Optional[bool] = Field(None, description="是否收藏过滤")
    style: Optional[str] = Field(None, description="风格过滤")
    keyword: Optional[str] = Field(None, description="关键词搜索")
```

### 4.3 Service层

新增文件 `backend/app/services/inspiration_service.py`:

```python
"""
灵感服务层
处理灵感的业务逻辑
"""

from typing import List, Optional, Tuple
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
    灵感服务类
    
    提供灵感的CRUD操作和业务逻辑
    """
    
    @staticmethod
    def create_inspiration(
        db: Session,
        title: str,
        content: str,
        keywords: Optional[List[str]] = None,
        style: Optional[str] = None,
        custom_prompt: Optional[str] = None,
        api_config_id: Optional[int] = None,
        model_name: Optional[str] = None,
        is_favorite: bool = False
    ) -> Inspiration:
        """
        创建灵感
        
        Args:
            db: 数据库会话
            title: 灵感标题
            content: 灵感内容
            keywords: 关键词列表
            style: 风格
            custom_prompt: 自定义提示词
            api_config_id: AI配置ID
            model_name: 模型名称
            is_favorite: 是否收藏
            
        Returns:
            Inspiration: 创建的灵感对象
        """
        inspiration = Inspiration(
            title=title,
            content=content,
            keywords=keywords,
            style=style,
            custom_prompt=custom_prompt,
            api_config_id=api_config_id,
            model_name=model_name,
            is_favorite=is_favorite
        )
        db.add(inspiration)
        db.commit()
        db.refresh(inspiration)
        return inspiration
    
    @staticmethod
    def get_inspiration_by_id(db: Session, inspiration_id: int) -> Optional[Inspiration]:
        """
        根据ID获取灵感
        
        Args:
            db: 数据库会话
            inspiration_id: 灵感ID
            
        Returns:
            Optional[Inspiration]: 灵感对象，不存在返回None
        """
        return db.query(Inspiration).filter(
            Inspiration.id == inspiration_id,
            Inspiration.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def get_inspirations(
        db: Session,
        query_params: InspirationQueryParams
    ) -> Tuple[List[Inspiration], int]:
        """
        获取灵感列表
        
        Args:
            db: 数据库会话
            query_params: 查询参数
            
        Returns:
            Tuple[List[Inspiration], int]: 灵感列表和总数
        """
        query = db.query(Inspiration).filter(Inspiration.deleted_at.is_(None))
        
        # 过滤收藏状态
        if query_params.is_favorite is not None:
            query = query.filter(Inspiration.is_favorite == query_params.is_favorite)
        
        # 过滤风格
        if query_params.style:
            query = query.filter(Inspiration.style == query_params.style)
        
        # 关键词搜索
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
        """
        inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
        if not inspiration:
            return None
        
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(inspiration, key, value)
        
        db.commit()
        db.refresh(inspiration)
        return inspiration
    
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
        """
        inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
        if not inspiration:
            return None
        
        inspiration.is_favorite = is_favorite
        db.commit()
        db.refresh(inspiration)
        return inspiration
    
    @staticmethod
    def delete_inspiration(db: Session, inspiration_id: int) -> bool:
        """
        删除灵感（软删除）
        
        Args:
            db: 数据库会话
            inspiration_id: 灵感ID
            
        Returns:
            bool: 是否删除成功
        """
        from datetime import datetime
        
        inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
        if not inspiration:
            return False
        
        inspiration.deleted_at = datetime.utcnow()
        db.commit()
        return True
```

### 4.4 Router层

新增文件 `backend/app/routers/inspirations.py`:

```python
"""
灵感相关的API路由
"""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.inspiration import (
    InspirationCreate,
    InspirationUpdate,
    InspirationFavorite,
    InspirationResponse,
    InspirationListResponse,
    InspirationQueryParams
)
from app.schemas.common import success_response
from app.services.inspiration_service import InspirationService
from app.services.ai_service import AIService

router = APIRouter(prefix="/api/v1", tags=["inspirations"])


@router.post(
    "/inspirations",
    summary="创建灵感（生成并保存）",
    description="调用AI生成灵感并保存到数据库"
)
def create_inspiration(
    request_data: InspirationCreate,
    db: Session = Depends(get_db)
):
    """
    创建灵感
    
    调用AI生成灵感并保存到数据库
    """
    try:
        # 调用AI服务生成灵感
        content = AIService.generate_inspirations(
            db=db,
            api_config_id=request_data.api_config_id,
            custom_prompt=request_data.custom_prompt,
            count=request_data.count,
            model_name=request_data.model_name or "gpt-3.5-turbo"
        )
        
        # 构建标题
        title = request_data.title
        if not title:
            title_parts = []
            if request_data.style:
                title_parts.append(f"{request_data.style}风格灵感")
            if request_data.keywords:
                title_parts.append("、".join(request_data.keywords))
            title = " - ".join(title_parts) if title_parts else "AI灵感"
        
        # 保存到数据库
        inspiration = InspirationService.create_inspiration(
            db=db,
            title=title,
            content=content,
            keywords=request_data.keywords,
            style=request_data.style,
            custom_prompt=request_data.custom_prompt,
            api_config_id=request_data.api_config_id,
            model_name=request_data.model_name
        )
        
        # 构建响应
        response_data = InspirationResponse.model_validate(inspiration)
        
        return success_response(
            data=response_data,
            message="灵感生成并保存成功",
            code=201
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/inspirations",
    summary="获取灵感列表",
    description="获取灵感列表，支持分页、排序和过滤"
)
def get_inspirations(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="排序方向"),
    is_favorite: Optional[bool] = Query(None, description="是否收藏过滤"),
    style: Optional[str] = Query(None, description="风格过滤"),
    keyword: Optional[str] = Query(None, description="关键词搜索"),
    db: Session = Depends(get_db)
):
    """获取灵感列表"""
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
    
    # 转换为响应模型
    items = [InspirationResponse.model_validate(i) for i in inspirations]
    
    list_response = InspirationListResponse(
        items=items,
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
    """获取灵感详情"""
    inspiration = InspirationService.get_inspiration_by_id(db, inspiration_id)
    if not inspiration:
        raise HTTPException(status_code=404, detail="灵感不存在")
    
    response_data = InspirationResponse.model_validate(inspiration)
    return success_response(data=response_data, message="获取成功", code=200)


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
    """更新灵感"""
    inspiration = InspirationService.update_inspiration(db, inspiration_id, update_data)
    if not inspiration:
        raise HTTPException(status_code=404, detail="灵感不存在")
    
    response_data = InspirationResponse.model_validate(inspiration)
    return success_response(data=response_data, message="更新成功", code=200)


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
    """切换收藏状态"""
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


@router.delete(
    "/inspirations/{inspiration_id}",
    summary="删除灵感",
    description="删除灵感（软删除）"
)
def delete_inspiration(
    inspiration_id: int,
    db: Session = Depends(get_db)
):
    """删除灵感"""
    success = InspirationService.delete_inspiration(db, inspiration_id)
    if not success:
        raise HTTPException(status_code=404, detail="灵感不存在")
    
    return success_response(data=None, message="删除成功", code=200)
```

---

## 5. 前端改造

### 5.1 类型定义更新

更新文件 `frontend/src/types/inspiration.ts`:

```typescript
/**
 * 灵感相关类型定义
 */

/**
 * 灵感接口
 */
export interface Inspiration {
  id: number;
  title: string;
  content: string;
  keywords?: string[];
  style?: string;
  custom_prompt?: string;
  api_config_id?: number;
  model_name?: string;
  is_favorite: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 创建灵感参数
 */
export interface CreateInspirationParams {
  api_config_id: number;
  custom_prompt: string;
  count?: number;
  model_name?: string;
  keywords?: string[];
  style?: string;
  title?: string;
}

/**
 * 更新灵感参数
 */
export interface UpdateInspirationParams {
  title?: string;
  content?: string;
  keywords?: string[];
  style?: string;
}

/**
 * 灵感查询参数
 */
export interface InspirationQueryParams {
  page?: number;
  page_size?: number;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
  is_favorite?: boolean;
  style?: string;
  keyword?: string;
}

/**
 * 灵感列表响应
 */
export interface InspirationListResponse {
  items: Inspiration[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}
```

### 5.2 服务层更新

更新文件 `frontend/src/services/inspirationService.ts`:

```typescript
import api from './api';
import type {
  Inspiration,
  CreateInspirationParams,
  UpdateInspirationParams,
  InspirationQueryParams,
  InspirationListResponse,
} from '@/types/inspiration';

/**
 * 灵感服务
 */
export const inspirationService = {
  /**
   * 创建灵感（生成并保存）
   */
  async create(params: CreateInspirationParams): Promise<Inspiration> {
    const response = await api.post<{ code: number; message: string; data: Inspiration }>(
      '/inspirations',
      params
    );
    return response.data;
  },

  /**
   * 获取灵感列表
   */
  async getList(params?: InspirationQueryParams): Promise<InspirationListResponse> {
    const response = await api.get<{ code: number; message: string; data: InspirationListResponse }>(
      '/inspirations',
      { params }
    );
    return response.data;
  },

  /**
   * 获取灵感详情
   */
  async getById(id: number): Promise<Inspiration> {
    const response = await api.get<{ code: number; message: string; data: Inspiration }>(
      `/inspirations/${id}`
    );
    return response.data;
  },

  /**
   * 更新灵感
   */
  async update(id: number, params: UpdateInspirationParams): Promise<Inspiration> {
    const response = await api.put<{ code: number; message: string; data: Inspiration }>(
      `/inspirations/${id}`,
      params
    );
    return response.data;
  },

  /**
   * 切换收藏状态
   */
  async toggleFavorite(id: number, isFavorite: boolean): Promise<{ id: number; is_favorite: boolean }> {
    const response = await api.put<{ code: number; message: string; data: { id: number; is_favorite: boolean } }>(
      `/inspirations/${id}/favorite`,
      { is_favorite: isFavorite }
    );
    return response.data;
  },

  /**
   * 删除灵感
   */
  async delete(id: number): Promise<void> {
    await api.delete(`/inspirations/${id}`);
  },
};

export default inspirationService;
```

### 5.3 页面改造要点

更新文件 `frontend/src/pages/Project/Inspiration/index.tsx`:

主要改动：
1. 引入 `inspirationService` 服务
2. 页面加载时调用 `getList({ is_favorite: true })` 获取收藏列表
3. 生成灵感时调用 `create()` 方法保存到数据库
4. 收藏按钮调用 `toggleFavorite()` 方法
5. 删除按钮调用 `delete()` 方法

---

## 6. 数据库迁移

### 6.1 迁移脚本

创建新的Alembic迁移文件：

```python
# alembic/versions/002_add_inspirations_table.py

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers
revision = '002_add_inspirations'
down_revision = '001_initial_schema'
branch_labels = None
depends_on = None


def upgrade():
    # 创建inspirations表
    op.create_table(
        'inspirations',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False, comment='灵感标题'),
        sa.Column('content', sa.Text(), nullable=False, comment='灵感内容（Markdown格式）'),
        sa.Column('keywords', postgresql.JSONB(astext_type=sa.Text()), nullable=True, comment='关键词列表（JSON数组）'),
        sa.Column('style', sa.String(length=100), nullable=True, comment='风格（可选，支持预设或用户自定义）'),
        sa.Column('custom_prompt', sa.Text(), nullable=True, comment='自定义提示词'),
        sa.Column('api_config_id', sa.Integer(), nullable=True, comment='使用的AI配置ID'),
        sa.Column('model_name', sa.String(length=100), nullable=True, comment='使用的模型名称'),
        sa.Column('is_favorite', sa.Boolean(), nullable=False, server_default='false', comment='是否收藏'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id')
    )
    
    # 创建索引
    op.create_index('idx_inspirations_is_favorite', 'inspirations', ['is_favorite'])
    op.create_index('idx_inspirations_created_at', 'inspirations', ['created_at'])
    op.create_index('idx_inspirations_deleted_at', 'inspirations', ['deleted_at'])
    op.create_index('idx_inspirations_style', 'inspirations', ['style'])


def downgrade():
    op.drop_index('idx_inspirations_style', table_name='inspirations')
    op.drop_index('idx_inspirations_deleted_at', table_name='inspirations')
    op.drop_index('idx_inspirations_created_at', table_name='inspirations')
    op.drop_index('idx_inspirations_is_favorite', table_name='inspirations')
    op.drop_table('inspirations')
```

---

## 7. 测试用例

### 7.1 后端测试

新增文件 `backend/tests/test_inspirations.py`:

```python
"""
灵感功能测试
"""

import pytest
from fastapi.testclient import TestClient


class TestInspirations:
    """灵感功能测试类"""
    
    def test_create_inspiration(self, client: TestClient):
        """测试创建灵感"""
        request_data = {
            "api_config_id": 1,
            "custom_prompt": "风格：创意\n关键词：冒险、魔法",
            "count": 3,
            "model_name": "gpt-3.5-turbo",
            "keywords": ["冒险", "魔法"],
            "style": "创意",
            "title": "创意风格灵感"
        }
        
        response = client.post("/api/v1/inspirations", json=request_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["code"] == 201
        assert "data" in data
        assert data["data"]["title"] == "创意风格灵感"
        assert data["data"]["is_favorite"] == False
    
    def test_get_inspirations(self, client: TestClient):
        """测试获取灵感列表"""
        response = client.get("/api/v1/inspirations")
        
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "items" in data["data"]
    
    def test_toggle_favorite(self, client: TestClient):
        """测试切换收藏状态"""
        # 先创建一个灵感
        create_data = {
            "api_config_id": 1,
            "custom_prompt": "测试灵感",
            "count": 1
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 切换收藏状态
        response = client.put(
            f"/api/v1/inspirations/{inspiration_id}/favorite",
            json={"is_favorite": True}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["data"]["is_favorite"] == True
    
    def test_delete_inspiration(self, client: TestClient):
        """测试删除灵感"""
        # 先创建一个灵感
        create_data = {
            "api_config_id": 1,
            "custom_prompt": "测试灵感",
            "count": 1
        }
        create_response = client.post("/api/v1/inspirations", json=create_data)
        inspiration_id = create_response.json()["data"]["id"]
        
        # 删除灵感
        response = client.delete(f"/api/v1/inspirations/{inspiration_id}")
        
        assert response.status_code == 200
        
        # 验证已删除
        get_response = client.get(f"/api/v1/inspirations/{inspiration_id}")
        assert get_response.status_code == 404
```

---

## 8. 实现步骤

### 8.1 后端实现顺序

1. 创建 Model 文件 `backend/app/models/inspiration.py`
2. 创建 Schema 文件 `backend/app/schemas/inspiration.py`
3. 创建 Service 文件 `backend/app/services/inspiration_service.py`
4. 创建 Router 文件 `backend/app/routers/inspirations.py`
5. 在 `backend/app/models/__init__.py` 中导入新模型
6. 在 `backend/app/main.py` 中注册新路由
7. 创建数据库迁移脚本
8. 运行迁移
9. 编写测试用例
10. 运行测试

### 8.2 前端实现顺序

1. 创建类型定义文件 `frontend/src/types/inspiration.ts`
2. 创建服务文件 `frontend/src/services/inspirationService.ts`
3. 更新灵感页面 `frontend/src/pages/Project/Inspiration/index.tsx`
4. 测试功能

---

## 9. 注意事项

1. **数据一致性**：灵感生成后立即保存，确保不会丢失
2. **性能优化**：灵感内容可能很长，列表接口不返回完整内容，详情接口才返回
3. **搜索优化**：关键词搜索使用 PostgreSQL 的 ILIKE 实现模糊匹配
4. **风格可选**：style 字段为可选字段，用户可以选择预设风格或自定义输入，也可以不填写
5. **错误处理**：所有接口需要完善的错误处理和提示
6. **测试覆盖**：确保所有接口都有测试用例
4. **错误处理**：所有接口需要完善的错误处理和提示
5. **测试覆盖**：确保所有接口都有测试用例

---

## 10. 前端风格选择器组件设计

### 10.1 组件功能

风格选择器支持两种输入方式：
1. **预设风格选择**：点击预设按钮快速选择
2. **自定义输入**：用户手动输入任意风格

### 10.2 预设风格列表

```typescript
// 预设风格配置
const PRESET_STYLES = [
  { name: '创意', color: 'from-purple-500 to-pink-500', icon: '💡' },
  { name: '悬疑', color: 'from-blue-500 to-cyan-500', icon: '🔍' },
  { name: '浪漫', color: 'from-red-500 to-pink-500', icon: '💕' },
  { name: '科幻', color: 'from-indigo-500 to-purple-500', icon: '🚀' },
  { name: '奇幻', color: 'from-emerald-500 to-teal-500', icon: '🌟' },
  { name: '现实', color: 'from-gray-500 to-slate-500', icon: '🏙️' },
  { name: '历史', color: 'from-amber-500 to-orange-500', icon: '📜' },
  { name: '搞笑', color: 'from-yellow-500 to-orange-500', icon: '😄' },
  { name: '恐怖', color: 'from-gray-700 to-gray-900', icon: '👻' },
  { name: '热血', color: 'from-red-600 to-orange-500', icon: '🔥' },
];
```

### 10.3 组件实现

```tsx
import { useState } from 'react';

interface StyleSelectorProps {
  value?: string;
  onChange: (style: string) => void;
}

export function StyleSelector({ value, onChange }: StyleSelectorProps) {
  const [isCustomMode, setIsCustomMode] = useState(false);
  const [customStyle, setCustomStyle] = useState('');

  // 检查当前值是否为预设风格
  const isPresetStyle = PRESET_STYLES.some(s => s.name === value);

  const handlePresetClick = (styleName: string) => {
    setIsCustomMode(false);
    onChange(styleName);
  };

  const handleCustomSubmit = () => {
    if (customStyle.trim()) {
      onChange(customStyle.trim());
      setCustomStyle('');
    }
  };

  return (
    <div className="space-y-3">
      {/* 预设风格按钮 */}
      <div className="grid grid-cols-5 gap-2">
        {PRESET_STYLES.map((s) => (
          <button
            key={s.name}
            className={`px-3 py-2 rounded-lg text-sm font-medium transition-all ${
              value === s.name
                ? `bg-gradient-to-r ${s.color} text-white shadow-lg scale-105`
                : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-600'
            }`}
            onClick={() => handlePresetClick(s.name)}
          >
            {s.icon} {s.name}
          </button>
        ))}
      </div>

      {/* 自定义输入区域 */}
      <div className="flex items-center gap-2">
        <input
          type="text"
          className="flex-1 px-4 py-2 border-2 border-gray-200 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-purple-500 focus:border-transparent dark:bg-gray-700 dark:text-white transition-all"
          placeholder="或输入自定义风格..."
          value={isPresetStyle ? '' : value || ''}
          onChange={(e) => {
            setIsCustomMode(true);
            onChange(e.target.value);
          }}
        />
        {!isPresetStyle && value && (
          <button
            className="px-4 py-2 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-xl"
            onClick={() => onChange('')}
          >
            清除
          </button>
        )}
      </div>

      {/* 当前选中的风格显示 */}
      {value && (
        <div className="text-sm text-gray-500 dark:text-gray-400">
          当前风格：
          <span className="font-medium text-gray-700 dark:text-gray-300 ml-1">
            {value}
          </span>
        </div>
      )}
    </div>
  );
}
```

### 10.4 设计要点

1. **可选性**：风格字段完全可选，用户可以不选择任何风格
2. **预设优先**：预设风格按钮展示在上方，方便快速选择
3. **自定义支持**：下方输入框支持用户输入任意风格
4. **清除功能**：用户可以清除已选择的风格
5. **当前值显示**：显示当前选中的风格名称
6. **视觉反馈**：选中的预设风格有明显的视觉高亮
