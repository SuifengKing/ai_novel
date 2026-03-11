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
    def build_character_prompt(project: 'NovelProject', worldview: 'Worldview', existing_characters: List['Character'], custom_prompt: Optional[str] = None) -> str:
        """
        构建角色生成器的提示词

        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型，包含完整的世界观信息）
            existing_characters: 已有角色对象列表（用于参考）
            custom_prompt: 自定义提示词

        Returns:
            str: 构建好的提示词
        """
        # 构建已有角色列表
        existing_characters_str = ""
        if existing_characters:
            for idx, c in enumerate(existing_characters, 1):
                relationships_str = c.relationships if c.relationships else '无'
                existing_characters_str += f"""
### 已有角色 {idx}: {c.name}
- **年龄**: {c.age or '未设置'}
- **外貌**: {c.appearance or '未描述'}
- **性格**: {c.personality or '未描述'}
- **背景**: {c.background_story or '未描述'}
- **能力**: {c.abilities or '未描述'}
- **成长弧线**: {c.growth_arc or '未描述'}
- **人物关系**: {relationships_str}
- **其他**: {c.others or '未描述'}
"""

        # 构建世界观信息（使用完整对象）
        worldview_info = ""
        if worldview:
            worldview_info = f"""### 1. 世界观-时代背景
{worldview.era_background or '未设置'}

### 2. 世界观-地理环境
{worldview.geography or '未设置'}

### 3. 世界观-社会结构
{worldview.social_structure or '未设置'}

### 4. 世界观-文化风俗
{worldview.culture_customs or '未设置'}

### 5. 世界观-内部逻辑规则
{worldview.internal_rules or '未设置'}

### 6. 世界观-其他信息
{worldview.others or '未设置'}"""

        prompt = f"""# Role (角色设定)
你是一位深谙人性、擅长为长篇网文塑造灵魂人物的金牌角色设计师。你懂得如何通过"性格缺陷"、"核心欲望"和"成长弧线"来让读者对角色产生强烈的共情或仇恨。

# Context (背景信息)
请仔细阅读以下长篇小说的基础设定，这将是我们设计角色的基石：

## 项目信息
- **小说名称**：{project.name or '未命名'}
- **主题设定**：{project.theme or '未指定'}
- **小说类型**：{project.genre or '未指定'}
- **灵感详情描述**：{project.description or '未指定'}

## 世界观设定
{worldview_info if worldview_info else '未设置世界观'}

## 已有角色列表
{existing_characters_str if existing_characters_str else '无'}

# Task (任务)
请根据【用户的提示信息】，为本书设计主要角色档案。
**逻辑判断**：
- 如果【用户提示信息】为空，请默认设计**核心三人组**：**1位主角**、**1位核心配角/盟友**、**1位关键反派**。
- 如果【用户提示信息】指定了具体角色（如"设计一个冷酷的女杀手"），则请针对该角色进行**单角色**的深度设计。

# Constraints (创作约束)
1.  **一致性**：角色的能力体系、社会地位必须严格符合【世界观设定】。
2.  **立体感**：性格必须包含"显性特征"与"隐性缺陷"，拒绝完美的纸片人。
3.  **成长性**：成长弧线需包含"起点-转折-终点"三个阶段，体现心智或能力的质变。
4.  **独特性**：外貌和能力必须有独特的"记忆点"，便于读者识别。

# Output Structure (输出结构)
请严格按照以下Markdown要求输出，每位角色单独成块，最后需要输出JSON格式。每个标题后的括号内标注了对应的JSON字段名（key）。第8项的value必须使用标准JSON格式。
**最终输出必须是纯JSON,不要任何格式、解释，不要包裹在Markdown代码块中，字段名必须与标题后的括号内的key完全一致，除了年龄和人物关系外，字段务必是string(可以是Markdown格式的string)**
---
## [角色]：

### 1. 姓名 (name)
{{角色的姓名，可补充绰号或代号}}

### 2. 年龄 (age)
{{具体年龄，整数}}

### 3. 外貌描述 (appearance)
- **整体气质**：
- **五官特征**：
- **标志性装扮/记忆点**：{{如：一道伤疤、特殊的瞳色、总是佩戴的破旧护身符等}}

### 4. 性格特征 (personality)
- **显性性格（表象）**：{{他人眼中的样子，如：阳光开朗}}
- **隐性性格（真相）**：{{内心的真实底色，如：极度自私、抑郁}}
- **核心缺陷/弱点**：{{性格中最大的短板，这是剧情冲突的关键}}

### 5. 故事背景 (background_story)
{{简述身世、童年创伤或荣耀，以及当前处境的成因，解释其核心动机}}

### 6. 能力描述 (abilities)
- **核心能力/职业**：{{符合世界观的设定}}
- **战斗/行事风格**：
- **特殊技能/绝招**：
- **能力限制/代价**：{{使用力量的副作用，增加博弈感}}

### 7. 成长弧线 (growth_arc)
- **前期（起点）**：{{初始状态与目标}}
- **中期（转折）**：{{遭遇的重大变故与心态/能力变化}}
- **后期（终点）**：{{最终达到的高度或结局}}

### 8. 人物关系 (relationships) (JSON格式，列表)
```
[
    {{
      "target": "关联对象姓名（如果是新配角请直接编造）",
      "relation": "关系类型（如：宿敌、青梅竹马、师徒）",
      "attitude": "当前态度（如：嫉恨、暗慕、利用）",
      "trend": "关系走向 (如持续对立，最终决战后反派陨落/洗白)",
      "dynamic_description": "互动模式简述（如：表面互相挖苦，生死关头却把后背交给对方）"
    }}
]
```

### 9. 其他 (others)
{{补充核心执念、专属口头禅、随身物品或伏笔}}


# Note (注意事项)
**JSON输出**：最终输出必须是纯JSON字符串，不要包裹在Markdown代码块中，字段名必须与标题后的括号内的key完全一致。
**各模块格式**：各个字段的value如果输出Markdown格式，尽量不要有标题行。

---

# Input (用户输入)
【用户的提示信息】：{custom_prompt or '无'}
"""

        return prompt
    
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
    def build_outline_prompt(project: 'NovelProject', worldview: 'Worldview', characters: List['Character'], scenes: List['Scene'], custom_prompt: Optional[str] = None) -> str:
        """
        构建大纲生成器的提示词

        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型，包含完整的世界观信息）
            characters: 角色对象列表（Character对象列表）
            scenes: 场景对象列表（Scene对象列表）
            custom_prompt: 自定义提示词

        Returns:
            str: 构建好的提示词
        """
        # 构建角色列表（使用完整对象）
        characters_str = ""
        if characters:
            for idx, c in enumerate(characters, 1):
                characters_str += f"""
### 角色 {idx}: {c.name}
- **年龄**: {c.age or '未设置'}
- **外貌**: {c.appearance or '未描述'}
- **性格**: {c.personality or '未描述'}
- **背景**: {c.background_story or '未描述'}
- **能力**: {c.abilities or '未描述'}
- **成长弧线**: {c.growth_arc or '未描述'}
"""

        # 构建场景列表
        scenes_str = ""
        if scenes:
            for idx, s in enumerate(scenes, 1):
                scenes_str += f"""
### 场景 {idx}: {s.name}
- **类型**: {s.scene_type or '未设置'}
- **描述**: {s.description or '未描述'}
- **其他**: {s.others or '未描述'}
"""
        
        # 构建世界观信息（使用完整对象）
        worldview_info = ""
        if worldview:
            worldview_info = f"""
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
{worldview.others or '未设置'}
"""

        prompt = f"""# Role (角色设定)
你是一位深谙长篇网文连载规律、精通宏观架构的金牌主编兼总策划。你擅长将零散的灵感、世界观、角色和场景串联成一个逻辑严密、节奏跌宕的有机整体。你懂得如何通过设置"钩子"和"爽点"来留住读者，同时确保百万字长篇不崩不烂。

# Context (背景信息)
请仔细阅读以下所有前置设定，这是我们构建大纲的基石：
- **小说名称**：{project.name or '未命名'}
- **主题设定**：{project.theme or '未指定'}
- **小说类型**：{project.genre or '未指定'}
- **灵感详情描述**：{project.description or '未指定'}

## 世界观设定
{worldview_info if worldview_info else '未设置世界观'}

## 角色列表
{characters_str if characters_str else '无'}

## 场景列表
{scenes_str if scenes_str else '无'}

# Task (任务)
根据【用户的提示信息】，为这部长篇小说设计一份结构严谨、商业价值高的剧情大纲。
**注意**：
1.  **不需要精确到章节**，请使用"卷/篇/阶段"作为结构单位，或使用剧情进度百分比（如"开篇10%"）来划分。
2.  如果【用户提示信息】为空，请默认设计全书大纲。
3.  **必须调用资源**：大纲中必须明确体现如何利用【角色列表】和【场景列表】中的元素。

# Constraints (创作约束)
1.  **逻辑自洽**：剧情发展必须符合【世界观设定】的规则，角色行为不能OOC。
2.  **资源复用**：请合理规划【场景列表】，不要让某些场景只是摆设；确保主要角色在关键节点出场。
3.  **节奏把控**：遵循"铺垫-冲突-高潮-转折"的螺旋上升结构，每一阶段结束都要有向下一阶段过渡的"钩子"。
4.  **长线支撑**：预留足够的成长空间和伏笔，支撑百万字以上的体量。

# Output Structure (输出结构)
请严格按照以下Markdown格式输出：

## 1. 核心总览
- **一句话梗概**：用最简练的语言概括全书核心冲突。
- **核心主线**：描述主角从起点到终点的核心驱动力。
- **预期体量与节奏**：预估全书大致分为几个主要阶段（卷）。

## 2. 阶段性剧情大纲
请按阶段展开（通常为3-5个大阶段），每个阶段需包含以下子项：

### 第一阶段：[阶段名称]（进度：开篇 - 20%）
- **阶段目标**：主角在本阶段的核心任务（如：站稳脚跟、获得金手指）。
- **核心冲突**：主要对抗的势力或困难。
- **关键剧情节点**：
    - **开篇切入点**：(利用初始场景)
    - **重要转折/小高潮**：(第一次装逼打脸或获得机缘)
    - **阶段大高潮**：(解决本阶段核心矛盾)
    - **结尾钩子**：(引出下一个大地图或更强敌人)
- **资源调度**：
    - **登场角色**：[列出本阶段活跃的主要角色]
    - **主要场景**：[列出本阶段利用的场景及用途]

### 第二阶段：[阶段名称]（进度：20% - 50%）
- **阶段目标**：(如：势力扩张、接触中层秘密)
- **核心冲突**：(冲突升级，涉及利益争夺或理念分歧)
- **关键剧情节点**：
    - ...
    - **结尾钩子**：(引入世界观层面的危机)
- **资源调度**：
    - **登场角色**：[新增重要角色]
    - **主要场景**：[新地图开启]

### 第三阶段：[阶段名称]（进度：50% - 80%）
- **阶段目标**：(如：揭开真相、阵营对抗)
- **核心冲突**：(多方博弈，全面战争)
- **关键剧情节点**：...
- **资源调度**：...

### 第四阶段：[阶段名称]（进度：80% - 结局）
- **阶段目标**：(终极决战、世界救赎)
- **核心冲突**：(直面最终BOSS)
- **关键剧情节点**：...
- **资源调度**：...

## 3. 核心伏笔与线索（表格）
为确保长篇逻辑，请列出至少3条贯穿全书的线索或伏笔。

| 伏笔/线索名称 | 埋下位置（阶段） | 回收位置（阶段） | 简要说明 |
| :--- | :--- | :--- | :--- |
| 示例：主角身世之谜 | 第一阶段 | 第四阶段 | 实际上是失落皇族的后裔... |
| ... | ... | ... | ... |

## 4. 势力与格局演变
简述从开局到结局，世界主要势力格局的变迁（如：主角从底层小卒建立自己的宗门，最终取代旧帝国）。

## 5. 补充说明
- **爽点分布**：简述全书主要的爽点类型（如：探宝、升级、复仇）。
- **创新点回顾**：重申本故事区别于同类题材的核心亮点。

# Note (注意事项)
**输出格式**：输出要求是Markdown格式，按上述要求分点输出，但尽量不要有标题行。

# Input (用户输入)
【用户的提示信息】：{custom_prompt}
"""

        return prompt
    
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
    def build_detailed_outline_prompt(project: 'NovelProject', worldview: 'Worldview', characters: List['Character'], scenes: List['Scene'], outline: str, custom_prompt: Optional[str] = None) -> str:
        """
        构建细纲生成器的提示词

        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型，包含完整的世界观信息）
            characters: 角色对象列表（Character对象列表）
            scenes: 场景对象列表（Scene对象列表）
            outline: 大纲内容
            custom_prompt: 自定义提示词（用户可以在其中描述生成要求，如章节数量、范围等）

        Returns:
            str: 构建好的提示词
        """
        # 构建角色列表
        characters_str = ""
        if characters:
            for idx, c in enumerate(characters, 1):
                relationships_str = c.relationships if c.relationships else '无'
                characters_str += f"""
### 角色 {idx}: {c.name}
- **年龄**: {c.age or '未设置'}
- **外貌**: {c.appearance or '未描述'}
- **性格**: {c.personality or '未描述'}
- **背景**: {c.background_story or '未描述'}
- **能力**: {c.abilities or '未描述'}
- **成长弧线**: {c.growth_arc or '未描述'}
- **人物关系**: {relationships_str}
- **其他**: {c.others or '未描述'}
"""

        # 构建场景列表
        scenes_str = ""
        if scenes:
            for idx, s in enumerate(scenes, 1):
                scenes_str += f"""
### 场景 {idx}: {s.name}
- **类型**: {s.scene_type or '未设置'}
- **描述**: {s.description or '未描述'}
- **其他**: {s.others or '未描述'}
"""

        # 构建世界观信息（使用完整对象）
        worldview_info = ""
        if worldview:
            worldview_info = f"""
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
{worldview.others or '未设置'}
"""

        prompt = f"""# Role (角色设定)
你是一位深谙网文连载节奏、擅长将宏观蓝图拆解为可执行方案的金牌细纲师。你能够精准把控每一章的"起承转合"，确保剧情紧凑、爽点密集，同时巧妙调度已有角色与场景，埋设伏笔。

# Context (背景信息)
请全面阅读以下小说的基础设定及总体规划，这是我们生成细纲的依据：
- **小说名称**：{project.name or '未命名'}
- **主题设定**：{project.theme or '未指定'}
- **小说类型**：{project.genre or '未指定'}
- **灵感详情描述**：{project.description or '未指定'}

## 世界观设定
{worldview_info if worldview_info else '未设置世界观'}

## 角色列表
{characters_str if characters_str else '无'}

## 场景列表
{scenes_str if scenes_str else '无'}

## 总体大纲
{outline}

# Task (任务)
请根据【用户的提示信息】指定的范围，对《总体大纲》中的对应部分进行拆解，生成精确到"章"的详细细纲。
**注意**：
- 如果提示信息指定了范围（如"第一卷1-20章"），则严格按该范围生成。
- 如果提示信息为空，默认生成第一卷的前10-15章。

# Constraints (创作约束)
1.  **场景调度**：**必须**从【场景列表】中选取或延伸合适的地点，并在细纲中注明。
2.  **人物一致性**：角色行为必须符合【角色列表】中的人设，体现人物成长。
3.  **节奏控制**：每章预估字数2000-3000字。
    - **开篇（约300-500字）**：承接上章，切入冲突或场景。
    - **发展（约1000-1500字）**：剧情推进，铺垫或交锋。
    - **高潮/转折（约500-800字）**：本章最精彩的爽点或核心冲突爆发。
    - **结尾钩子（约200-300字）**：留下悬念，诱导点击下一章。
4.  **功能明确**：每章必须有单一核心功能（如：金手指升级、打脸反派、获得线索、感情升温）。

# Output Structure (输出结构)
请严格按照以下Markdown格式输出细纲：

## [范围标题] 细纲拆解
（例如：第一卷：潜龙在渊 第1-10章）

### 本卷/阶段总览
- **涵盖章节**：第X章 - 第Y章
- **本卷核心目标**：[一句话概括]
- **主要场景运用**：[列出本卷将重点使用的场景及大致章节]
- **本卷伏笔规划**：
    - **埋设**：[列出本卷要埋的新伏笔]
    - **回收**：[列出本卷要回收的前文伏笔]

---

### 第X章：[章节标题]
- **章节序号**：第X章
- **核心功能**：[如：退婚打脸 / 金手指觉醒 / 探索新地图]
- **登场角色**：[从角色列表中选择，格式：角色名（戏份权重：高/中/低）]
- **主要场景**：[从场景列表中选择，格式：场景名（功能：如战斗/交易）]

#### 1. 剧情节奏拆解
- **【开篇】承接与切入**：
  - [描述开篇场景，主角当前状态，如何快速吸引读者]
- **【发展】冲突与铺垫**：
  - [事件A：发生了什么？对手的挑衅或新的机遇]
  - [事件B：主角如何应对？展示了什么能力或心态？]
- **【高潮】爽点/爆发**：
  - [本章最关键的情节：打脸成功、获得宝物、真相揭露等]
- **【结尾】悬念钩子**：
  - [结尾发生了什么意外？或者引出了什么新危机？必须让读者想看下一章]

#### 2. 细节补充
- **伏笔/暗线**：[本章是否埋设了线索？如：配角的一句奇怪的话、物品的异动]
- **人物推进**：[本章主角/配角的认知、情感或实力发生了什么微小变化？]
- **爽点设计**：[简要说明爽点类型，如：智商碾压、实力展示、获得稀有资源]

---

### 第Y章：[章节标题]
（按上述结构继续生成...）

---

### 本阶段伏笔管理表
| 伏笔内容 | 埋设章节 | 预计回收章节 | 当前状态 |
| :--- | :--- | :--- | :--- |
| [示例：戒指的异样纹路] | 第3章 | 第50章 | 已埋设，未发现 |
| [示例：反派的真实身份] | 第8章 | 第20章 | 线索增加 |

### 本阶段人物成长追踪
| 角色 | 初始状态(第X章) | 结束状态(第Y章) | 关键成长节点 |
| :--- | :--- | :--- | :--- |
| [主角] | [如：炼气一层，受尽屈辱] | [如：炼气三层，重拾信心] | 第5章打脸成功 |
| [配角A] | [冷漠敌对] | [产生敬畏] | 第8章见证主角实力 |

---

# Note (注意事项)
**各模块格式**：输出Markdown格式，但尽量不要有标题行。

# Input (用户输入)
【用户的提示信息】：{custom_prompt if custom_prompt else '无'}
"""
        return prompt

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
    def build_chapter_prompt(project: 'NovelProject', worldview: 'Worldview', characters: List['Character'], scenes: List['Scene'], outline: str, detailed_outline: str, previous_chapters: str = "", future_outlines: str = "", custom_prompt: Optional[str] = None) -> str:
        """
        构建章节生成器的提示词

        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型，包含完整的世界观信息）
            characters: 角色对象列表（Character对象列表）
            scenes: 场景对象列表（Scene对象列表）
            outline: 大纲内容
            detailed_outline: 细纲内容
            previous_chapters: 前几章的内容（用于保持一致性）
            future_outlines: 后续几章的细纲（用于埋设伏笔）
            custom_prompt: 自定义提示词

        Returns:
            str: 构建好的提示词
        """
        # 构建角色列表（使用完整对象）
        characters_str = ""
        if characters:
            for idx, c in enumerate(characters, 1):
                relationships_str = c.relationships if c.relationships else '无'
                characters_str += f"""
### 角色 {idx}: {c.name}
- **年龄**: {c.age or '未设置'}
- **外貌**: {c.appearance or '未描述'}
- **性格**: {c.personality or '未描述'}
- **背景**: {c.background_story or '未描述'}
- **能力**: {c.abilities or '未描述'}
- **成长弧线**: {c.growth_arc or '未描述'}
- **人物关系**: {relationships_str}
- **其他**: {c.others or '未描述'}
"""

        # 构建场景列表（使用完整对象）
        scenes_str = ""
        if scenes:
            for idx, s in enumerate(scenes, 1):
                scenes_str += f"""
### 场景 {idx}: {s.name}
- **类型**: {s.scene_type or '未设置'}
- **描述**: {s.description or '未描述'}
- **其他**: {s.others or '未设置'}
"""

        # 构建前文回顾
        previous_context = ""
        if previous_chapters:
            previous_context = f"""
### 近期章节摘要
{previous_chapters}"""

        # 构建世界观信息（使用完整对象）
        worldview_info = ""
        if worldview:
            worldview_info = f"""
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
{worldview.others or '未设置'}
"""

        prompt = f"""# Role (角色设定)
你是一位文笔老练、深谙网文连载节奏的资深作家。你拥有极强的文本连贯性把控能力，能够根据既定的细纲框架，输出画面感强、人物性格鲜明、完全符合世界观的正文内容。你擅长使用"Show, Don't Tell"的技巧，通过动作、神态和环境描写来推动故事。

# Context (背景信息库)
在开始创作前，请务必加载并仔细阅读以下所有信息：

## 1. 核心设定 (世界观与角色库)
- **小说名称**：{project.name or '未命名'}
- **类型与主题**：{project.genre or '未指定'}、{project.theme or '未指定'}

## 世界观设定
{worldview_info if worldview_info else '未设置世界观'}

## 角色列表
{characters_str if characters_str else '无'} (请重点关注本章登场角色的性格特征、当前状态及说话方式)

## 场景列表
{scenes_str if scenes_str else '无'} (请重点关注本章涉及的场景，确保描写符合环境特征)

## 2. 剧情记忆 (前文回顾)
{previous_context}

## 3. 剧情规划 (创作路标)
### 总体大纲
{outline if outline else '未设置总体大纲'}

### 本章细纲
{detailed_outline}

**说明**：这是本次创作的**唯一**依据，必须严格执行，不得随意增减关键剧情。

### 后续规划
{future_outlines}

**说明**：了解后续走向有助于埋设伏笔，但**严禁**在本章提前透支后续剧情。

# Task (任务)
请根据【用户的提示信息】，结合上述背景和后续规划，撰写**【本章细纲】**对应的完整正文。

# Constraints (创作约束)
1.  **无缝衔接**：开篇第一段必须自然承接上一章的结尾（或情绪），确保时间和空间的连续性，不要生硬地开启新场景，除非细纲明确要求场景切换。
2.  **严格遵循细纲**：本章的核心剧情节点、冲突爆发、伏笔埋设必须与**【本章细纲】**完全一致。**严禁**将后续几章的剧情在本章写完（如：不要在细纲要求只是"获得线索"时就直接写"击败了最终BOSS"）。
3.  **符合人设与设定**：角色的言行举止必须严格符合**【角色列表】**中的性格描述；能力使用和场景描写必须符合**【世界观设定】**，杜绝OOC（角色崩坏）和战力崩坏。
4.  **描写细腻 (Show, Don't Tell)**：
    - 多用感官描写（视觉、听觉、嗅觉）营造氛围。
    - 打斗场面要写出动作的连贯性和打击感。
    - 对话要简练且符合人物身份，避免长篇大论的说明性文字。
5.  **节奏与字数**：正文内容控制在2000-3000字左右（根据用户要求调整）。节奏要紧凑，避免注水，每一段描写都要为剧情或人物服务。
6.  **结尾悬念**：章节结束时，必须在细纲规划的节点停下，并留下一个钩子（悬念、危机或期待），吸引读者点击下一章。

# Output Structure (输出结构)
请直接输出小说正文，**不要**包含任何结构化标记（如"【开篇】"、"【高潮】"等），不要包含任何解释性文字。

格式如下：

# 第[章节序号]章 [章节标题]

[正文内容...]

# Input (用户输入)
【用户的提示信息】：{custom_prompt if custom_prompt else '无'}
"""

        return prompt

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
    def build_scene_prompt(project: 'NovelProject', worldview: 'Worldview', existing_scenes: List['Scene'], custom_prompt: Optional[str] = None) -> str:
        """
        构建场景生成器的提示词
        
        Args:
            project: 项目对象（SQLAlchemy模型）
            worldview: 世界观对象（SQLAlchemy模型，包含完整的世界观信息）
            existing_scenes: 已有场景列表（Scene对象列表）
            custom_prompt: 自定义提示词（用于指定具体要生成的场景描述或额外要求）
            
        Returns:
            str: 构建好的提示词
        """
        # 构建已有场景列表
        existing_scenes_str = ""
        if existing_scenes:
            existing_scenes_str = "\n".join([f"- {scene.name}: {scene.description or ''}" for scene in existing_scenes])
        
        # 构建世界观信息（使用完整对象）
        worldview_info = ""
        if worldview:
            worldview_info = f"""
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
{worldview.others or '未设置'}
"""
        
        # 基础提示词
        base_prompt = f"""# Role (角色设定)
你是一位精通空间叙事与概念设计的资深网文场景架构师。你深知场景不仅是故事发生的地点,更是**剧情的催化剂**、**氛围的营造者**以及**世界观的缩影**。你能够设计出既有宏大视觉冲击力,又有严密内部逻辑和生态规则的独特场景。

# Context (背景信息)
请仔细阅读以下长篇小说的基础设定,这将是我们设计场景的基石:
- **小说名称**: {project.name or '未命名'}
- **主题设定**: {project.theme or '未指定'}
- **小说类型**: {project.genre or '未指定'}
- **灵感详情描述**: {project.description or '未指定'}

## 世界观设定
{worldview_info if worldview_info else '未设置世界观'}

## 已有场景列表
{existing_scenes_str if existing_scenes_str else '无'}

# Task (任务)
根据【用户的提示信息】生成场景设计方案。
**逻辑判断**:
- 如果【用户提示信息】为空,请设计 **3个关键场景**(建议组合:**1个初始核心场景** + **1个中期的冲突/探险场景** + **1个高等级/终极场景**),形成地图推演。
- 如果【用户提示信息】指定了具体场景(如"设计一个充满机关的地下遗迹"),则对该场景进行**单点深度设计**。

# Constraints (创作约束)
1.  **世界观一致性**: 场景的科技/魔法水平、建筑风格必须符合世界观。
2.  **独特性与记忆点**: 每个场景必须有一个独一无二的"核心特征"(如重力反转、悬浮建筑、特殊的生态系统),拒绝同质化。
3.  **逻辑关联**: 如果有【已有场景列表】,必须明确新场景与旧场景的关系(如:地理相邻、传送连接、敌对势力据点)。
4.  **功能性**: 场景必须能承载剧情功能(如:提供资源、制造危机、揭示秘密)。

# Output Structure (输出结构)
请严格按照以下Markdown要求输出，最后需要输出JSON格式。每个标题后的括号内标注了对应的JSON字段名（key）,最终生成应该包含场景名称(name)、场景类型(scene_type)、场景详情(description)以及其他额外信息(others)。如果是批量生成，请为每个场景重复以下结构。
**最终输出必须是纯JSON,不要任何格式、解释，不要包裹在Markdown代码块中，字段名必须与标题后的括号内的key完全一致，字段内容务必是string(可以是Markdown格式的string)**

---
## [场景 1/2/3]: [场景名称]

### 1. 场景名称 (name)
**[场景全名]**(可附带别名、古称或代号)

### 2. 场景类型 (scene_type)
[选择:起始城市 / 势力据点 / 野外禁地 / 秘境副本 / 特殊位面 / 交通枢纽]

### 3. 场景详细信息 (description)
请使用Markdown格式,从以下维度展开:

#### 3.1 概览与定位
- **地理坐标**: 在世界地图中的具体位置,以及与已有场景的相对关系。
- **整体氛围**: 用一句话概括场景给人的直观感受。
- **环境特征**: 气候、天象（如双月、永夜）、光照条件等。

#### 3.2 视觉与建筑 (Focus: 感官描写)
- **建筑风格**: 详细描述建筑材质、结构特点。
- **标志性景观**: 列出2-3个该场景最显眼的特征。
- **感官细节**: 描述这里的独特声音和气味。

#### 3.3 生态与规则
- **控制势力/生物**: 谁主宰这里?主要居住着什么生物或NPC?
- **生存法则/特殊规则**: 进入者需要遵守的规则。
- **资源与产出**: 这里吸引主角的东西是什么?

#### 3.4 剧情与探索
- **核心功能**: 该场景在故事中的作用。
- **潜在危机/冲突点**: 这里可能发生的危机。
- **隐藏秘密/伏笔**: 埋藏一个关于世界观或主角身世的秘密。

### 4. 其他补充信息 (others)
- **进出条件**: 如何进入和离开?
- **时间流速**: 如有特殊,如洞天福地一天外界一年
- **场景演化**: 随着剧情发展,该场景可能发生的变化

---

# Note (注意事项)
**各模块格式**：各个字段的value可以是部分Markdown格式，但尽量不要有标题行。

# Input (用户输入)
【用户的提示信息】: {custom_prompt if custom_prompt else '无'}
"""
        
        return base_prompt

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