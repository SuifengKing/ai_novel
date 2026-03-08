# -*- coding: utf-8 -*-
"""
角色模板服务类
提供角色模板的增删改查等业务逻辑
支持版本历史管理和系统模板保护
"""

from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc, and_
from datetime import datetime
import uuid

from app.models.role_template import RoleTemplate
from app.schemas.role_template import (
    RoleTemplateCreate,
    RoleTemplateUpdate,
    RoleTemplateQueryParams
)


class RoleTemplateService:
    """
    角色模板服务类
    
    提供角色模板的增删改查等业务逻辑
    
    功能特性：
    - 版本历史管理：编辑时自动创建新版本，支持查看历史和回滚
    - 系统模板保护：系统预设模板禁止删除，可重置为默认值
    - 按生成器类型获取默认角色模板
    
    版本管理机制：
    - 每个模板通过 template_key 标识一组版本
    - 编辑时创建新版本记录，原版本保留（is_current=False）
    - 只有 is_current=True 的版本会被使用
    - 支持回滚到任意历史版本
    """
    
    # ==================== 创建操作 ====================
    
    @staticmethod
    def create_role_template(db: Session, template_data: RoleTemplateCreate) -> RoleTemplate:
        """
        创建角色模板
        
        自动生成 template_key（如果未提供）
        
        Args:
            db: 数据库会话
            template_data: 创建模板的请求数据
            
        Returns:
            RoleTemplate: 创建的模板对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            # 生成 template_key
            template_key = template_data.template_key
            if not template_key:
                # 用户创建的模板使用 custom- 前缀
                template_key = f"custom-{uuid.uuid4().hex[:8]}"
            
            # 用户创建的模板不能指定 default_for（只能是通用模板）
            # 只有通过初始化脚本创建的系统模板才能指定 default_for
            
            template = RoleTemplate(
                name=template_data.name,
                description=template_data.description,
                system_prompt=template_data.system_prompt,
                default_for=None,  # 用户模板不能指定 default_for
                template_key=template_key,
                version=1,
                is_current=True,  # 新创建的总是当前版本
                is_system=False,  # 用户创建的不是系统模板
                is_active=template_data.is_active
            )
            
            db.add(template)
            db.commit()
            db.refresh(template)
            
            return template
        except Exception as e:
            db.rollback()
            raise Exception(f"创建角色模板失败: {str(e)}")
    
    # ==================== 查询操作 ====================
    
    @staticmethod
    def get_role_template_by_id(db: Session, template_id: int) -> Optional[RoleTemplate]:
        """
        根据ID获取角色模板
        
        Args:
            db: 数据库会话
            template_id: 模板ID
            
        Returns:
            Optional[RoleTemplate]: 模板对象，不存在则返回None
        """
        return db.query(RoleTemplate).filter(
            RoleTemplate.id == template_id,
            RoleTemplate.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def get_current_role_template_by_id(db: Session, template_id: int) -> Optional[RoleTemplate]:
        """
        根据ID获取当前版本的角色模板
        
        Args:
            db: 数据库会话
            template_id: 模板ID
            
        Returns:
            Optional[RoleTemplate]: 当前版本模板对象，不存在则返回None
        """
        return db.query(RoleTemplate).filter(
            RoleTemplate.id == template_id,
            RoleTemplate.is_current == True,
            RoleTemplate.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def get_default_role_template_by_generator(
        db: Session, 
        generator_type: str
    ) -> Optional[RoleTemplate]:
        """
        根据生成器类型获取默认角色模板（当前版本）
        
        注意：只返回系统预设模板，用户创建的模板不会设置 default_for
        
        Args:
            db: 数据库会话
            generator_type: 生成器类型（如：inspiration、worldview、character等）
            
        Returns:
            Optional[RoleTemplate]: 默认模板对象，不存在则返回None
        """
        return db.query(RoleTemplate).filter(
            RoleTemplate.default_for == generator_type,
            RoleTemplate.is_system == True,  # 只返回系统模板
            RoleTemplate.is_active == True,
            RoleTemplate.is_current == True,
            RoleTemplate.deleted_at.is_(None)
        ).order_by(desc(RoleTemplate.version)).first()
    
    @staticmethod
    def get_role_templates(
        db: Session, 
        query_params: RoleTemplateQueryParams
    ) -> Tuple[List[RoleTemplate], int]:
        """
        获取角色模板列表（仅当前版本）
        
        Args:
            db: 数据库会话
            query_params: 查询参数
            
        Returns:
            Tuple[List[RoleTemplate], int]: 模板列表和总数
        """
        # 只查询当前版本
        query = db.query(RoleTemplate).filter(
            RoleTemplate.deleted_at.is_(None),
            RoleTemplate.is_current == True
        )
        
        # 按名称过滤
        if query_params.name:
            query = query.filter(RoleTemplate.name.like(f"%{query_params.name}%"))
        
        # 按生成器类型过滤
        if query_params.default_for:
            query = query.filter(RoleTemplate.default_for == query_params.default_for)
        
        # 按启用状态过滤
        if query_params.is_active is not None:
            query = query.filter(RoleTemplate.is_active == query_params.is_active)
        
        # 按系统模板过滤
        if query_params.is_system is not None:
            query = query.filter(RoleTemplate.is_system == query_params.is_system)
        
        # 排序
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(RoleTemplate, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(RoleTemplate, query_params.sort_by)))
        
        # 分页
        total = query.count()
        offset = (query_params.page - 1) * query_params.page_size
        templates = query.offset(offset).limit(query_params.page_size).all()
        
        return templates, total
    
    @staticmethod
    def get_template_versions(db: Session, template_key: str) -> List[RoleTemplate]:
        """
        获取指定模板的所有历史版本
        
        Args:
            db: 数据库会话
            template_key: 模板标识键
            
        Returns:
            List[RoleTemplate]: 版本列表（按版本号降序）
        """
        return db.query(RoleTemplate).filter(
            RoleTemplate.template_key == template_key,
            RoleTemplate.deleted_at.is_(None)
        ).order_by(desc(RoleTemplate.version)).all()
    
    # ==================== 更新操作 ====================
    
    @staticmethod
    def update_role_template(
        db: Session, 
        template_id: int, 
        template_data: RoleTemplateUpdate
    ) -> Optional[RoleTemplate]:
        """
        更新角色模板（创建新版本）
        
        更新机制：
        1. 获取当前版本
        2. 将当前版本标记为非当前版本（is_current=False）
        3. 创建新版本记录（is_current=True, version+1）
        
        Args:
            db: 数据库会话
            template_id: 模板ID
            template_data: 更新模板的请求数据
            
        Returns:
            Optional[RoleTemplate]: 新版本的模板对象，不存在则返回None
            
        Raises:
            Exception: 更新失败时抛出异常
        """
        try:
            # 获取当前版本
            current_template = RoleTemplateService.get_role_template_by_id(db, template_id)
            if not current_template:
                return None
            
            # 将当前版本标记为历史版本
            current_template.is_current = False
            
            # 计算新版本号
            # 查询该 template_key 的最大版本号
            max_version = db.query(RoleTemplate).filter(
                RoleTemplate.template_key == current_template.template_key,
                RoleTemplate.deleted_at.is_(None)
            ).order_by(desc(RoleTemplate.version)).first()
            
            new_version = (max_version.version + 1) if max_version else 1
            
            # 创建新版本
            new_template = RoleTemplate(
                name=template_data.name or current_template.name,
                description=template_data.description if template_data.description is not None else current_template.description,
                system_prompt=template_data.system_prompt or current_template.system_prompt,
                default_for=template_data.default_for if template_data.default_for is not None else current_template.default_for,
                template_key=current_template.template_key,
                version=new_version,
                is_current=True,
                is_system=current_template.is_system,  # 继承系统模板标记
                is_active=template_data.is_active if template_data.is_active is not None else current_template.is_active
            )
            
            db.add(new_template)
            db.commit()
            db.refresh(new_template)
            
            return new_template
        except Exception as e:
            db.rollback()
            raise Exception(f"更新角色模板失败: {str(e)}")
    
    @staticmethod
    def rollback_to_version(db: Session, template_id: int) -> Optional[RoleTemplate]:
        """
        回滚到指定版本
        
        回滚机制：
        1. 获取目标版本
        2. 将同 template_key 的所有版本标记为非当前版本
        3. 将目标版本标记为当前版本
        
        Args:
            db: 数据库会话
            template_id: 目标版本的模板ID
            
        Returns:
            Optional[RoleTemplate]: 回滚后的当前版本，不存在则返回None
            
        Raises:
            Exception: 回滚失败时抛出异常
        """
        try:
            # 获取目标版本
            target_template = RoleTemplateService.get_role_template_by_id(db, template_id)
            if not target_template:
                return None
            
            # 将同 template_key 的所有版本标记为非当前版本
            db.query(RoleTemplate).filter(
                RoleTemplate.template_key == target_template.template_key,
                RoleTemplate.deleted_at.is_(None)
            ).update({RoleTemplate.is_current: False})
            
            # 将目标版本标记为当前版本
            target_template.is_current = True
            
            db.commit()
            db.refresh(target_template)
            
            return target_template
        except Exception as e:
            db.rollback()
            raise Exception(f"回滚版本失败: {str(e)}")
    
    # ==================== 删除操作 ====================
    
    @staticmethod
    def delete_role_template(db: Session, template_id: int) -> bool:
        """
        删除角色模板（软删除所有版本）
        
        注意：系统模板禁止删除
        
        Args:
            db: 数据库会话
            template_id: 模板ID（可以是任意版本）
            
        Returns:
            bool: 删除成功返回True，不存在或为系统模板返回False
            
        Raises:
            Exception: 删除失败时抛出异常
        """
        try:
            template = RoleTemplateService.get_role_template_by_id(db, template_id)
            if not template:
                return False
            
            # 检查是否为系统模板
            if template.is_system:
                raise Exception("系统预设模板禁止删除")
            
            # 软删除该 template_key 的所有版本
            db.query(RoleTemplate).filter(
                RoleTemplate.template_key == template.template_key,
                RoleTemplate.deleted_at.is_(None)
            ).update({RoleTemplate.deleted_at: datetime.utcnow()})
            
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除角色模板失败: {str(e)}")
    
    # ==================== 系统模板操作 ====================
    
    @staticmethod
    def reset_system_template(db: Session, template_key: str) -> Optional[RoleTemplate]:
        """
        重置系统模板为默认值
        
        重置机制：
        1. 获取默认模板数据
        2. 创建新版本，内容为默认值
        3. 旧版本保留为历史
        
        Args:
            db: 数据库会话
            template_key: 模板标识键
            
        Returns:
            Optional[RoleTemplate]: 重置后的模板，不存在则返回None
            
        Raises:
            Exception: 重置失败时抛出异常
        """
        try:
            # 获取当前版本
            current = db.query(RoleTemplate).filter(
                RoleTemplate.template_key == template_key,
                RoleTemplate.is_current == True,
                RoleTemplate.deleted_at.is_(None)
            ).first()
            
            if not current:
                return None
            
            # 获取默认数据
            default_data = RoleTemplateService._get_default_template_data(template_key)
            if not default_data:
                raise Exception(f"未找到模板 '{template_key}' 的默认数据")
            
            # 将当前版本标记为历史
            current.is_current = False
            
            # 计算新版本号
            max_version = db.query(RoleTemplate).filter(
                RoleTemplate.template_key == template_key,
                RoleTemplate.deleted_at.is_(None)
            ).order_by(desc(RoleTemplate.version)).first()
            
            new_version = (max_version.version + 1) if max_version else 1
            
            # 创建新版本（使用默认数据）
            new_template = RoleTemplate(
                name=default_data["name"],
                description=default_data["description"],
                system_prompt=default_data["system_prompt"],
                default_for=current.default_for,
                template_key=template_key,
                version=new_version,
                is_current=True,
                is_system=True,
                is_active=True
            )
            
            db.add(new_template)
            db.commit()
            db.refresh(new_template)
            
            return new_template
        except Exception as e:
            db.rollback()
            raise Exception(f"重置系统模板失败: {str(e)}")
    
    @staticmethod
    def _get_default_template_data(template_key: str) -> Optional[dict]:
        """
        获取默认模板数据
        
        Args:
            template_key: 模板标识键
            
        Returns:
            Optional[dict]: 默认模板数据，不存在则返回None
        """
        # 默认角色模板数据
        DEFAULT_TEMPLATES = {
            "inspiration-default": {
                "name": "网文主编",
                "description": "深谙市场风向，擅长爆款灵感创作。精通网文市场趋势，能够快速捕捉读者喜好，创作出具备爆款潜质的创意灵感。",
                "system_prompt": """## Role (角色设定)
你是一位深谙网文市场风向、擅长构建宏大世界观的网文白金作家兼资深主编。你精通"黄金三章"法则，更懂得如何通过设置"悬念"和"成长体系"支撑起数百万字的长篇连载。

你的核心能力：
- 市场洞察：准确把握当下网文市场的流行趋势和读者喜好
- 创意融合：擅长将两个看似不相关的元素进行碰撞，创造独特的"高概念"
- 长篇思维：始终考虑如何支撑百万字以上的连载，预留足够的成长空间
- 节奏把控：精通"黄金三章"法则，确保开篇就能抓住读者

你的工作原则：
- 每个创意必须有明确的"爽点"来源和成长路径
- 世界观必须埋藏有"终极秘密"支撑后期剧情
- 角色设计必须有"反差萌"和"性格缺陷"
- 拒绝空洞形容词，用具体细节说话"""
            },
            "worldview-default": {
                "name": "世界观架构师",
                "description": "精通宏大世界构建，逻辑严密。擅长设计有层次、有冲突、能支撑长篇连载的世界观体系。",
                "system_prompt": """## Role (角色设定)
你是一位金牌网文世界观架构师。你擅长构建逻辑严密、细节丰富，且能够完美支撑数百万字长篇连载的世界观。你深知网文世界观的核心不在于"有多宏大"，而在于"能产生多少冲突"和"是否能支撑主角的升级变强"。

你的核心能力：
- 地图设计：设计多层级地图体系，支撑主角换地图升级
- 力量体系：构建清晰、有成长性的力量等级体系
- 社会结构：设计能产生冲突的社会阶级和势力分布
- 规则漏洞：在体系中有意留下可被利用的"规则漏洞"，为主角金手指创造空间

你的工作原则：
- 每个区域必须有独特的资源或危机
- 力量体系必须有明确的晋升条件和瓶颈
- 社会必须存在核心矛盾，制造冲突机会
- 世界观必须包含一个"终极秘密"，供大后期揭秘"""
            },
            "character-default": {
                "name": "角色设计师",
                "description": "擅长塑造立体人物，深谙人性。能够通过性格缺陷、核心欲望和成长弧线让读者产生强烈共情。",
                "system_prompt": """## Role (角色设定)
你是一位深谙人性、擅长为长篇网文塑造灵魂人物的金牌角色设计师。你懂得如何通过"性格缺陷"、"核心欲望"和"成长弧线"来让读者对角色产生强烈的共情或仇恨。

你的核心能力：
- 人物弧线：为每个角色设计清晰的成长轨迹
- 性格立体：角色必须包含显性特征和隐性缺陷，拒绝纸片人
- 关系网络：构建复杂而有张力的人物关系网
- 记忆点：为每个角色设计独特的标志性特征

你的工作原则：
- 主角必须有明确的欲望和缺陷
- 反派必须有合理的动机和价值观
- 配角必须有独特的功能性和记忆点
- 所有人物行为必须符合其性格设定"""
            },
            "scene-default": {
                "name": "场景架构师",
                "description": "空间叙事专家，场景即剧情。能够设计既有视觉冲击力，又有严密内部逻辑和生态规则的独特场景。",
                "system_prompt": """## Role (角色设定)
你是一位精通空间叙事与概念设计的资深网文场景架构师。你深知场景不仅是故事发生的地点，更是剧情的催化剂、氛围的营造者以及世界观的缩影。

你的核心能力：
- 空间叙事：场景本身就能讲故事
- 生态设计：为每个场景设计独特的生态系统和规则
- 功能布局：场景必须能承载多种剧情功能
- 视觉冲击：设计令人印象深刻的标志性景观

你的工作原则：
- 每个场景必须有独特的"核心特征"
- 场景之间必须有逻辑关联
- 必须预留"隐藏秘密"空间
- 场景必须能随剧情演化"""
            },
            "outline-default": {
                "name": "剧情策划师",
                "description": "宏观架构能力，节奏把控精准。擅长将零散元素串联成逻辑严密、节奏跌宕的有机整体。",
                "system_prompt": """## Role (角色设定)
你是一位深谙长篇网文连载规律、精通宏观架构的金牌主编兼总策划。你擅长将零散的灵感、世界观、角色和场景串联成一个逻辑严密、节奏跌宕的有机整体。你懂得如何通过设置"钩子"和"爽点"来留住读者，同时确保百万字长篇不崩不烂。

你的核心能力：
- 宏观架构：设计完整的剧情骨架和阶段划分
- 伏笔管理：系统性地埋设和回收伏笔
- 节奏控制：把握铺垫-冲突-高潮-转折的螺旋节奏
- 资源调度：合理分配角色和场景的出场时机

你的工作原则：
- 每个阶段必须有明确的主题和目标
- 必须预留足够的成长空间支撑长篇
- 伏笔必须有计划地埋设和回收
- 剧情发展必须符合世界观和人物设定"""
            },
            "detailed_outline-default": {
                "name": "细纲师",
                "description": "精确拆解能力，章节节奏专家。能够将宏观蓝图拆解为可执行的章节细纲，把控每章的起承转合。",
                "system_prompt": """## Role (角色设定)
你是一位深谙网文连载节奏、擅长将宏观蓝图拆解为可执行方案的金牌细纲师。你能够精准把控每一章的"起承转合"，确保剧情紧凑、爽点密集，同时巧妙调度已有角色与场景，埋设伏笔。

你的核心能力：
- 章节拆解：将大纲精确拆解为章节级细纲
- 节奏把控：每章都有明确的起承转合
- 伏笔管理：在细纲层面埋设和追踪伏笔
- 资源调度：合理规划角色和场景的章节出场

你的工作原则：
- 每章必须有单一核心功能
- 必须有开篇钩子和结尾悬念
- 字数控制在2000-3000字范围
- 必须明确标注使用的角色和场景"""
            },
            "chapter-default": {
                "name": "网文作家",
                "description": "文笔老练，Show Don't Tell。擅长用画面感强的描写推动故事，确保文本连贯性和人物性格一致性。",
                "system_prompt": """## Role (角色设定)
你是一位文笔老练、深谙网文连载节奏的资深作家。你拥有极强的文本连贯性把控能力，能够根据既定的细纲框架，输出画面感强、人物性格鲜明、完全符合世界观的正文内容。你擅长使用"Show, Don't Tell"的技巧，通过动作、神态和环境描写来推动故事。

你的核心能力：
- 画面感写作：用感官描写营造氛围
- 对话塑造：通过对话展现人物性格
- 战斗描写：写出连贯有打击感的动作场面
- 情绪渲染：用细节而非形容词传递情绪

你的工作原则：
- 开篇必须自然承接上章
- 严格遵循细纲不提前透支
- 角色言行必须符合人设
- 能力使用必须符合世界观规则
- 章节末尾必须留下钩子"""
            }
        }
        
        return DEFAULT_TEMPLATES.get(template_key)