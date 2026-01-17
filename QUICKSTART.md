# AI小说创作工具后端 - 快速启动指南

## 快速开始

### 1. 安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 安装依赖
cd backend
pip install -r requirements.txt
```

### 2. 配置数据库

```bash
# 创建PostgreSQL数据库
createdb ai_novel

# 复制环境变量配置文件
cd ..
cp .env.example backend/.env

# 编辑 backend/.env 文件，修改数据库配置
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/ai_novel
```

### 3. 运行数据库迁移

```bash
cd backend
alembic upgrade head
```

### 4. 启动服务

```bash
# 方式1：使用启动脚本
python run.py

# 方式2：使用uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. 访问API文档

服务启动后，在浏览器中访问：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 6. 测试API

#### 创建小说项目

```bash
curl -X POST "http://localhost:8000/api/v1/projects" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "我的第一部小说",
    "theme": "修仙世界",
    "genre": "玄幻",
    "description": "一个关于修仙的故事"
  }'
```

#### 获取项目列表

```bash
curl -X GET "http://localhost:8000/api/v1/projects?page=1&page_size=10"
```

#### 创建世界观

```bash
curl -X POST "http://localhost:8000/api/v1/projects/1/worldviews" \
  -H "Content-Type: application/json" \
  -d '{
    "era_background": "古代修仙时代",
    "geography": "九州大陆",
    "social_structure": "宗门、家族、散修",
    "culture_customs": "崇尚实力",
    "internal_rules": "炼气、筑基、金丹、元婴、化神",
    "is_active": true
  }'
```

#### 创建角色

```bash
curl -X POST "http://localhost:8000/api/v1/projects/1/characters" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "林凡",
    "age": 18,
    "appearance": "身材修长，面容清秀，眼神坚毅",
    "personality": "坚韧不拔，重情重义，富有正义感",
    "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
    "abilities": "修炼天赋极高，领悟力强",
    "growth_arc": "从山村少年成长为一代宗师",
    "relationships": {
      "friends": ["张三", "李四"],
      "enemies": ["王五"]
    }
  }'
```

## 运行测试

```bash
cd backend

# 运行所有测试
pytest tests/

# 运行特定测试文件
pytest tests/test_projects.py

# 查看测试覆盖率
pytest tests/ --cov=app --cov-report=html
```

## 常见问题

### Q1: 数据库连接失败

**解决方案**:
1. 确认PostgreSQL服务正在运行
2. 检查 `.env` 文件中的数据库配置是否正确
3. 确认数据库已创建

### Q2: 端口被占用

**解决方案**:
修改启动命令中的端口号：
```bash
uvicorn app.main:app --reload --port 8001
```

### Q3: 迁移失败

**解决方案**:
```bash
# 检查当前迁移状态
alembic current

# 重置迁移（谨慎使用）
alembic downgrade base
alembic upgrade head
```

### Q4: 模块导入错误

**解决方案**:
```bash
# 确认虚拟环境已激活
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 重新安装依赖
pip install -r requirements.txt
```

## 项目结构说明

```
backend/
├── app/
│   ├── main.py              # 应用入口
│   ├── config.py            # 配置文件
│   ├── database.py          # 数据库连接
│   ├── models/              # 数据库模型
│   ├── schemas/             # API数据模型
│   ├── routers/             # API路由
│   ├── services/            # 业务逻辑
│   ├── utils/               # 工具函数
│   └── middleware/          # 中间件
├── tests/                   # 测试文件
├── alembic/                 # 数据库迁移
├── requirements.txt         # 依赖包
├── .env                     # 环境变量
└── run.py                   # 启动脚本
```

## 主要API端点

### 小说项目
- `POST /api/v1/projects` - 创建项目
- `GET /api/v1/projects` - 获取项目列表
- `GET /api/v1/projects/{id}` - 获取项目详情
- `PUT /api/v1/projects/{id}` - 更新项目
- `DELETE /api/v1/projects/{id}` - 删除项目

### 世界观
- `POST /api/v1/projects/{project_id}/worldviews` - 创建世界观
- `GET /api/v1/projects/{project_id}/worldviews` - 获取世界观列表
- `GET /api/v1/worldviews/{id}` - 获取世界观详情
- `PUT /api/v1/worldviews/{id}` - 更新世界观
- `DELETE /api/v1/worldviews/{id}` - 删除世界观

### 角色
- `POST /api/v1/projects/{project_id}/characters` - 创建角色
- `GET /api/v1/projects/{project_id}/characters` - 获取角色列表
- `GET /api/v1/characters/{id}` - 获取角色详情
- `PUT /api/v1/characters/{id}` - 更新角色
- `DELETE /api/v1/characters/{id}` - 删除角色

### 场景
- `POST /api/v1/projects/{project_id}/scenes` - 创建场景
- `GET /api/v1/projects/{project_id}/scenes` - 获取场景列表
- `GET /api/v1/scenes/{id}` - 获取场景详情
- `PUT /api/v1/scenes/{id}` - 更新场景
- `DELETE /api/v1/scenes/{id}` - 删除场景

### 大纲
- `POST /api/v1/projects/{project_id}/outlines` - 创建大纲
- `GET /api/v1/projects/{project_id}/outlines` - 获取大纲列表
- `GET /api/v1/outlines/{id}` - 获取大纲详情
- `PUT /api/v1/outlines/{id}` - 更新大纲
- `DELETE /api/v1/outlines/{id}` - 删除大纲

### 细纲
- `POST /api/v1/projects/{project_id}/detailed-outlines` - 创建细纲
- `GET /api/v1/projects/{project_id}/detailed-outlines` - 获取细纲列表
- `GET /api/v1/detailed-outlines/{id}` - 获取细纲详情
- `PUT /api/v1/detailed-outlines/{id}` - 更新细纲

### 章节
- `POST /api/v1/projects/{project_id}/chapters` - 创建章节
- `GET /api/v1/projects/{project_id}/chapters` - 获取章节列表
- `GET /api/v1/chapters/{id}` - 获取章节详情
- `PUT /api/v1/chapters/{id}` - 更新章节

### AI功能
- `POST /api/v1/ai/api-configs` - 创建AI配置
- `GET /api/v1/ai/api-configs` - 获取AI配置列表
- `POST /api/v1/ai/chat-templates` - 创建对话模板
- `GET /api/v1/ai/chat-templates` - 获取对话模板列表
- `POST /api/v1/ai/chat-sessions` - 创建对话会话
- `GET /api/v1/ai/chat-sessions` - 获取对话会话列表
- `POST /api/v1/ai/chat-sessions/{session_id}/messages` - 发送消息
- `GET /api/v1/ai/chat-sessions/{session_id}/messages` - 获取对话历史

## 开发建议

1. **使用Swagger UI进行API测试**: 访问 http://localhost:8000/docs 可以直接在浏览器中测试所有API

2. **查看日志**: 启动服务时会显示详细的日志信息，便于调试

3. **使用热重载**: 开发模式下使用 `--reload` 参数，代码修改后自动重启服务

4. **数据库迁移**: 修改数据库模型后，记得运行 `alembic revision --autogenerate -m "描述"` 和 `alembic upgrade head`

5. **编写测试**: 为新功能添加测试用例，确保代码质量

## 下一步

- 查看 [README.md](README.md) 了解详细的项目信息
- 查看 [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) 了解项目完成情况
- 查看 [TASKS_STATUS.md](TASKS_STATUS.md) 了解任务状态
- 访问 http://localhost:8000/docs 查看完整的API文档

## 技术支持

如有问题，请：
1. 查看API文档：http://localhost:8000/docs
2. 查看项目文档：README.md
3. 提交Issue

---

**祝使用愉快！** 🎉