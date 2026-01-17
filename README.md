# AI小说创作工具后端

一个基于FastAPI的AI小说创作工具后端系统，提供完整的项目管理、世界观设定、角色管理、大纲编写等功能。

## 项目简介

AI小说创作工具后端是一个功能完整的小说创作辅助系统，支持：
- 小说项目管理
- 世界观设定与版本管理
- 场景库管理
- 角色管理与关系网络
- 大纲与细纲管理
- 章节内容管理
- AI对话与生成功能

## 技术栈

- **后端框架**: Python 3.11+ + FastAPI
- **数据库**: PostgreSQL 14+
- **ORM**: SQLAlchemy 2.0+
- **API文档**: Swagger UI (FastAPI内置)
- **测试框架**: pytest
- **数据库迁移**: Alembic

## 项目结构

```
ai_novel_v2/
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI应用入口
│   │   ├── config.py               # 配置管理
│   │   ├── database.py             # 数据库连接
│   │   ├── models/                 # 数据库模型
│   │   ├── schemas/                # Pydantic模型
│   │   ├── routers/                # API路由
│   │   ├── services/               # 业务逻辑服务
│   │   ├── utils/                  # 工具函数
│   │   └── middleware/             # 中间件
│   ├── tests/                      # 测试
│   ├── alembic/                    # 数据库迁移
│   ├── requirements.txt            # 依赖包
│   └── .env                        # 环境变量
├── frontend/                   # 前端项目（预留）
└── README.md                   # 项目说明
```

## 安装步骤

### 1. 环境要求

- Python 3.11+
- PostgreSQL 14+
- pip

### 2. 克隆项目

```bash
git clone <repository-url>
cd ai_novel_v2
```

### 3. 创建虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 4. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 5. 配置环境变量

复制 `.env.example` 文件为 `.env` 并修改配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
# 应用配置
APP_NAME=AI小说创作工具后端
APP_VERSION=1.0.0
DEBUG=True

# 数据库配置
DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_novel

# API配置
API_V1_PREFIX=/api/v1

# CORS配置
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8000"]
```

### 6. 初始化数据库

```bash
# 创建数据库
createdb ai_novel

# 运行数据库迁移
alembic upgrade head
```

## 运行方法

### 开发模式

```bash
cd backend
python -m app.main
```

或使用uvicorn：

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 生产模式

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API文档

启动服务后，访问以下地址查看API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 测试

### 运行所有测试

```bash
cd backend
pytest tests/
```

### 运行特定测试文件

```bash
pytest tests/test_projects.py
```

### 查看测试覆盖率

```bash
pytest tests/ --cov=app --cov-report=html
```

## API接口说明

### 统一响应格式

所有接口使用以下响应格式：

**成功响应**:
```json
{
    "code": 200,
    "message": "success",
    "data": {}
}
```

**失败响应**:
```json
{
    "code": 400,
    "message": "错误描述",
    "data": null
}
```

### 主要接口

#### 小说项目管理

- `POST /api/v1/projects` - 创建小说项目
- `GET /api/v1/projects/{project_id}` - 获取项目详情
- `PUT /api/v1/projects/{project_id}` - 更新项目
- `DELETE /api/v1/projects/{project_id}` - 删除项目
- `GET /api/v1/projects` - 查询项目列表

#### 世界观管理

- `POST /api/v1/projects/{project_id}/worldviews` - 创建世界观
- `GET /api/v1/worldviews/{worldview_id}` - 获取世界观详情
- `PUT /api/v1/worldviews/{worldview_id}` - 更新世界观
- `DELETE /api/v1/worldviews/{worldview_id}` - 删除世界观
- `GET /api/v1/projects/{project_id}/worldviews` - 查询历史世界观列表

#### 其他模块

场景、角色、大纲、细纲、章节等模块的接口结构类似，具体请参考API文档。

## 开发原则

1. **语言要求**: 所有代码使用中文注释
2. **测试覆盖**: 所有接口100%测试覆盖
3. **数据库约束**: 不使用外键，在应用代码层面控制
4. **开发方式**: 使用同步方式开发，不使用异步编程
5. **版本管理**: 支持软删除和版本管理

## 数据库设计

项目使用PostgreSQL数据库，主要表包括：

- `novel_projects` - 小说项目表
- `worldviews` - 世界观表
- `scenes` - 场景库表
- `characters` - 角色表
- `outlines` - 大纲表
- `detailed_outlines` - 细纲表
- `chapters` - 章节表
- `ai_api_configs` - AI API配置表
- `ai_chat_templates` - AI对话模板表
- `ai_chat_sessions` - AI对话会话表
- `ai_chat_messages` - AI对话消息表

## 常见问题

### 1. 数据库连接失败

检查 `.env` 文件中的数据库配置是否正确，确保PostgreSQL服务正在运行。

### 2. 迁移失败

确保数据库已创建，并且有足够的权限执行迁移操作。

### 3. 端口被占用

修改启动命令中的端口号，或停止占用8000端口的进程。

## 贡献指南

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 联系方式

如有问题，请提交Issue或联系项目维护者。