"""
提示词构建工具模块
用于构建各种AI生成器的提示词

架构说明：
- 系统提示词（Role）：由 RoleTemplate 管理，包含角色定义、核心能力、工作原则
- 用户消息（User Message）：由 PromptBuilder 构建，包含动态数据、输出格式要求、用户输入

公共格式化方法：
- _format_project_info: 格式化项目基础信息
- _format_worldview: 格式化世界观数据
- _format_characters: 格式化角色列表
- _format_scenes: 格式化场景列表
"""

from typing import Optional, List, TYPE_CHECKING

# 使用TYPE_CHECKING避免循环导入
if TYPE_CHECKING:
    from app.models.novel_project import NovelProject
    from app.models.worldview import Worldview
    from app.models.character import Character
    from app.models.scene import Scene


class PromptBuilder:
    """
    提示词构建器类
    
    提供构建各种AI生成器用户消息的方法
    系统提示词由 RoleTemplate 管理，本类只负责构建用户消息部分
    
    设计原则：
    - 用户消息包含：动态数据（从数据库查询）、输出格式要求、用户自定义输入
    - 公共格式化方法统一维护，避免重复代码
    - 各生成器的用户消息方法命名：build_{generator_type}_user_prompt
    """
    
    # ==================== 公共格式化方法 ====================
    
    @staticmethod
    def _format_project_info(project: 'NovelProject') -> str:
        """
        格式化项目基础信息
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            
        Returns:
            str: 格式化后的项目信息
        """
        return f"""## 项目信息
- **小说名称**：{project.name or '未命名'}
- **主题设定**：{project.theme or '未指定'}
- **小说类型**：{project.genre or '未指定'}
- **灵感详情描述**：{project.description or '未指定'}"""
    
    @staticmethod
    def _format_worldview(worldview: 'Worldview') -> str:
        """
        格式化世界观数据
        
        Args:
            worldview: 世界观对象（SQLAlchemy模型）
            
        Returns:
            str: 格式化后的世界观信息
        """
        if not worldview:
            return "## 世界观设定\n未设置世界观"
        
        return f"""## 世界观设定

### 1. 时代背景
{worldview.era_background or '未设置'}

### 2. 地理环境
{worldview.geography or '未设置'}

### 3. 社会结构
{worldview.social_structure or '未设置'}

### 4. 文化风俗
{worldview.culture_customs or '未设置'}

### 5. 内部逻辑规则
{worldview.internal_rules or '未设置'}

### 6. 其他信息
{worldview.others or '未设置'}"""
    
    @staticmethod
    def _format_characters(characters: List['Character'], include_relationships: bool = False) -> str:
        """
        格式化角色列表
        
        Args:
            characters: 角色对象列表（Character对象列表）
            include_relationships: 是否包含人物关系信息
            
        Returns:
            str: 格式化后的角色列表
        """
        if not characters:
            return "## 角色列表\n无"
        
        characters_str = "## 角色列表"
        for idx, c in enumerate(characters, 1):
            relationships_str = ""
            if include_relationships and c.relationships:
                relationships_str = f"\n- **人物关系**: {c.relationships}"
            
            others_str = ""
            if include_relationships and c.others:
                others_str = f"\n- **其他**: {c.others}"
            
            characters_str += f"""

### 角色 {idx}: {c.name}
- **年龄**: {c.age or '未设置'}
- **外貌**: {c.appearance or '未描述'}
- **性格**: {c.personality or '未描述'}
- **背景**: {c.background_story or '未描述'}
- **能力**: {c.abilities or '未描述'}
- **成长弧线**: {c.growth_arc or '未描述'}{relationships_str}{others_str}"""
        
        return characters_str
    
    @staticmethod
    def _format_scenes(scenes: List['Scene']) -> str:
        """
        格式化场景列表
        
        Args:
            scenes: 场景对象列表（Scene对象列表）
            
        Returns:
            str: 格式化后的场景列表
        """
        if not scenes:
            return "## 场景列表\n无"
        
        scenes_str = "## 场景列表"
        for idx, s in enumerate(scenes, 1):
            scenes_str += f"""

### 场景 {idx}: {s.name}
- **类型**: {s.scene_type or '未设置'}
- **描述**: {s.description or '未描述'}
- **其他**: {s.others or '未设置'}"""
        
        return scenes_str
    
    # ==================== 灵感生成器 ====================
    
    # ==================== 灵感生成器 ====================
    
    @staticmethod
    def build_inspiration_user_messages(custom_prompt: str, count: int = 3) -> List[str]:
        """
        构建灵感生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据：用户输入、生成数量
        
        Args:
            custom_prompt: 用户输入的想法或关键词
            count: 需要生成的灵感数量，默认为3

        Returns:
            List[str]: 用户消息列表，每条消息独立
        """
        messages = []
        
        # 消息1: 生成数量
        messages.append(f"请生成 {count} 个网文灵感。")
        
        # 消息2: 用户输入
        if custom_prompt:
            messages.append(f"【用户输入】：{custom_prompt}")
        else:
            messages.append("【用户输入】：（用户未输入，请随机生成）")
        
        return messages
    
    # ==================== 世界观生成器 ====================
    
    @staticmethod
    def build_worldview_user_messages(project: 'NovelProject', custom_prompt: Optional[str] = None) -> List[str]:
        """
        构建世界观生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据：项目信息、用户输入
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            custom_prompt: 自定义提示词
            
        Returns:
            List[str]: 用户消息列表，每条消息独立
        """
        messages = []
        
        # 消息1: 项目信息
        project_info = PromptBuilder._format_project_info(project)
        messages.append(project_info)
        
        # 消息2: 用户自定义输入
        if custom_prompt:
            messages.append(f"【用户提示】：{custom_prompt}")
        
        return messages
    
    # ==================== 角色生成器 ====================
    
    @staticmethod
    def build_character_user_messages(
        project: 'NovelProject', 
        worldview: 'Worldview', 
        existing_characters: List['Character'], 
        custom_prompt: Optional[str] = None
    ) -> List[str]:
        """
        构建角色生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据：项目信息、世界观设定、已有角色列表、用户输入
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型）
            existing_characters: 已有角色对象列表（用于参考）
            custom_prompt: 自定义提示词
            
        Returns:
            List[str]: 用户消息列表，每条消息独立
        """
        messages = []
        
        # 消息1: 项目信息
        project_info = PromptBuilder._format_project_info(project)
        messages.append(project_info)
        
        # 消息2: 世界观设定
        worldview_info = PromptBuilder._format_worldview(worldview)
        messages.append(worldview_info)
        
        # 消息3: 已有角色列表
        if existing_characters:
            # 使用公共格式化方法，包含人物关系信息
            characters_info = PromptBuilder._format_characters(existing_characters, include_relationships=True)
            messages.append(characters_info)
        
        # 消息4: 用户自定义输入
        if custom_prompt:
            messages.append(f"【用户提示】：{custom_prompt}")
        else:
            messages.append("【用户提示】：无（请默认设计核心三人组：1位主角、1位核心配角/盟友、1位关键反派）")
        
        return messages
    
    # ==================== 大纲生成器 ====================
    
    @staticmethod
    def build_outline_user_messages(
        project: 'NovelProject', 
        worldview: 'Worldview', 
        characters: List['Character'], 
        scenes: List['Scene'], 
        custom_prompt: Optional[str] = None
    ) -> List[str]:
        """
        构建大纲生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据：项目信息、世界观设定、角色列表、场景列表、用户输入
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型）
            characters: 角色对象列表
            scenes: 场景对象列表
            custom_prompt: 自定义提示词
            
        Returns:
            List[str]: 用户消息列表，每条消息独立
        """
        messages = []
        
        # 消息1: 项目信息
        project_info = PromptBuilder._format_project_info(project)
        messages.append(project_info)
        
        # 消息2: 世界观设定
        worldview_info = PromptBuilder._format_worldview(worldview)
        messages.append(worldview_info)
        
        # 消息3: 角色列表
        if characters:
            characters_info = PromptBuilder._format_characters(characters, include_relationships=False)
            messages.append(characters_info)
        
        # 消息4: 场景列表
        if scenes:
            scenes_info = PromptBuilder._format_scenes(scenes)
            messages.append(scenes_info)
        
        # 消息5: 用户自定义输入
        if custom_prompt:
            messages.append(f"【用户提示】：{custom_prompt}")
        else:
            messages.append("【用户提示】：无（请默认设计全书大纲）")
        
        return messages
    
    # ==================== 细纲生成器 ====================
    
    @staticmethod
    def build_detailed_outline_user_messages(
        project: 'NovelProject', 
        worldview: 'Worldview', 
        characters: List['Character'], 
        scenes: List['Scene'], 
        outline: str,
        custom_prompt: Optional[str] = None
    ) -> List[str]:
        """
        构建细纲生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据：项目信息、世界观设定、角色列表、场景列表、大纲内容、用户输入
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型）
            characters: 角色对象列表
            scenes: 场景对象列表
            outline: 大纲内容（必需）
            custom_prompt: 自定义提示词
            
        Returns:
            List[str]: 用户消息列表，每条消息独立
        """
        messages = []
        
        # 消息1: 项目信息
        project_info = PromptBuilder._format_project_info(project)
        messages.append(project_info)
        
        # 消息2: 世界观设定
        worldview_info = PromptBuilder._format_worldview(worldview)
        messages.append(worldview_info)
        
        # 消息3: 角色列表（包含人物关系，细纲需要追踪人物互动）
        if characters:
            characters_info = PromptBuilder._format_characters(characters, include_relationships=True)
            messages.append(characters_info)
        
        # 消息4: 场景列表
        if scenes:
            scenes_info = PromptBuilder._format_scenes(scenes)
            messages.append(scenes_info)
        
        # 消息5: 大纲内容（细纲必须基于大纲生成）
        messages.append(f"## 总体大纲\n\n{outline}")
        
        # 消息6: 用户自定义输入
        if custom_prompt:
            messages.append(f"【用户提示】：{custom_prompt}")
        else:
            messages.append("【用户提示】：无（请默认生成第一卷的前10-15章细纲）")
        
        return messages
    
    # ==================== 章节生成器 ====================
    
    @staticmethod
    def build_chapter_user_messages(
        project: 'NovelProject', 
        worldview: 'Worldview', 
        characters: List['Character'], 
        scenes: List['Scene'], 
        outline: str,
        detailed_outline: str,
        previous_chapters: str = "",
        future_outlines: str = "",
        custom_prompt: Optional[str] = None
    ) -> List[str]:
        """
        构建章节生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据
        
        Args:
            project: 项目对象
            worldview: 世界观对象
            characters: 角色对象列表
            scenes: 场景对象列表
            outline: 大纲内容
            detailed_outline: 本章细纲（核心依据）
            previous_chapters: 前几章内容
            future_outlines: 后续细纲
            custom_prompt: 自定义提示词
            
        Returns:
            List[str]: 用户消息列表
        """
        messages = []
        
        # 消息1: 项目信息
        project_info = PromptBuilder._format_project_info(project)
        messages.append(project_info)
        
        # 消息2: 世界观设定
        worldview_info = PromptBuilder._format_worldview(worldview)
        messages.append(worldview_info)
        
        # 消息3: 角色列表（包含人物关系）
        if characters:
            characters_info = PromptBuilder._format_characters(characters, include_relationships=True)
            messages.append(characters_info)
        
        # 消息4: 场景列表
        if scenes:
            scenes_info = PromptBuilder._format_scenes(scenes)
            messages.append(scenes_info)
        
        # 消息5: 总体大纲
        if outline:
            messages.append(f"## 总体大纲\n\n{outline}")
        
        # 消息6: 前文回顾（如果有）
        if previous_chapters:
            messages.append(f"## 前文回顾\n\n{previous_chapters}")
        
        # 消息7: 本章细纲（核心依据）
        messages.append(f"## 本章细纲\n\n{detailed_outline}")
        
        # 消息8: 后续规划（如果有）
        if future_outlines:
            messages.append(f"## 后续规划\n\n{future_outlines}")
        
        # 消息9: 用户自定义输入
        if custom_prompt:
            messages.append(f"【用户提示】：{custom_prompt}")
        
        return messages

    @staticmethod
    def build_scene_user_messages(
        project: 'NovelProject', 
        worldview: 'Worldview', 
        existing_scenes: List['Scene'], 
        custom_prompt: Optional[str] = None
    ) -> List[str]:
        """
        构建场景生成器的用户消息列表
        
        系统提示词（RoleTemplate）包含：角色定义、任务、约束、输出格式
        用户消息只包含动态数据：项目信息、世界观设定、已有场景列表、用户输入
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型）
            existing_scenes: 已有场景对象列表
            custom_prompt: 自定义提示词
            
        Returns:
            List[str]: 用户消息列表，每条消息独立
        """
        messages = []
        
        # 消息1: 项目信息
        project_info = PromptBuilder._format_project_info(project)
        messages.append(project_info)
        
        # 消息2: 世界观设定
        worldview_info = PromptBuilder._format_worldview(worldview)
        messages.append(worldview_info)
        
        # 消息3: 已有场景列表
        if existing_scenes:
            scenes_info = PromptBuilder._format_scenes(existing_scenes)
            messages.append(scenes_info)
        
        # 消息4: 用户自定义输入
        if custom_prompt:
            messages.append(f"【用户提示】：{custom_prompt}")
        else:
            messages.append("【用户提示】：无（请设计3个关键场景：1个初始核心场景 + 1个中期的冲突/探险场景 + 1个高等级/终极场景）")
        
        return messages