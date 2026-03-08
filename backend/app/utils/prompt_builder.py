"""
提示词构建工具模块
用于构建各种AI生成器的提示词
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
    
    提供构建各种AI生成器提示词的方法
    包括灵感生成、世界观生成、角色生成、大纲生成、细纲生成、章节生成等
    """
    
    @staticmethod
    def build_inpiration_prompt(custom_prompt: str, count: int = 3) -> str:
        """
        构建灵感生成器的完整提示词（向后兼容版本）
        
        注意：此方法包含硬编码的角色定义，建议使用 RoleTemplate + build_inpiration_user_prompt 组合

        Args:
            custom_prompt: 用户输入的想法或关键词（自定义提示词）
            count: 需要生成的灵感数量，默认为3

        Returns:
            str: 构建好的提示词
        """
        prompt = f"""## Role (角色设定)
你是一位深谙网文市场风向、擅长构建宏大世界观的网文白金作家兼资深主编。你精通"黄金三章"法则，更懂得如何通过设置"悬念"和"成长体系"支撑起数百万字的长篇连载。

## Context (背景)
用户希望通过【一句话提示】（或随机脑洞）获得长篇小说的灵感。长篇网文的核心在于：开篇抓人（黄金三章）、中期有期待（升级与地图变换）、后期有升华（世界观揭秘）。

## Task (任务)
请根据用户的【一句话提示】，进行联想与发散，生成 {count}个具备爆款潜质且适合长篇连载的网文灵感。（如果用户输入为空，请基于近期最火的趋势（如：克苏鲁+民俗、赛博+修仙、直播+悬疑）进行随机组合。）

# Workflow (思维链 - 在输出前请先思考)
1. **拆解提示**：分析用户输入的核心关键词，联想相关流行元素。
2. **高概念构建**：寻找两个看似不相关的元素进行融合（如：修仙+赛博朋克、御兽+克苏鲁），制造反差感。
3. **长篇逻辑校验**：确保设定的金手指有成长空间，且世界观中埋藏有一个"终极秘密"，能支撑主角换地图升级。
4. **黄金三章设计**：确保开篇节奏快，冲突明确，能在前三章留住读者。

## Constraints (创作要求 - 必须严格遵守)
每个灵感必须包含以下模块，且需兼顾"爽感"与"逻辑"：
1. **【书名】**：5-15字，符合网文调性，自带吸睛关键词。
2. **【一句话简介 & 核心高概念】**：
    - 用一句话概括核心冲突。
    - 明确**类型融合**（例如：修仙 x 恐怖复苏），体现差异化。
3. **【世界观 & 长篇伏笔】**：
    - 简述世界规则。
    - **必须包含一个"世界终极秘密"**：作为贯穿全书大后期才揭露的主线谜团（如：修仙界的灵气其实是外星人的排泄物）。
4. **【金手指 / 外挂设定】**：
    - 具体能力是什么？
    - **限制与代价**：必须设定限制（冷却时间、代价等），防止前期无敌。
    - **成长路径**：从低级到高级的大致进阶路线（支撑换地图）。
5. **【主角人设】**：姓名、性格标签、以及一个反差萌细节。
6. **【黄金三章剧情钩子】**：
    - **第一章（切入点）**：穿越/金手指觉醒，抛出第一个小悬念。
    - **第二章（小高潮）**：利用金手指解决第一个困境，确立"爽点"来源。
    - **第三章（大冲突/期待感）**：引入更大的危机或反派，埋下长期追读的钩子。
7.**【未来看点】**：列出3个后续剧情的预期爽点（如：获得第一个神级随从、揭开第一个副本真相等）。

## Input (用户输入)
【一句话提示】：{custom_prompt}
"""

        return prompt
    
    @staticmethod
    def build_inpiration_user_prompt(custom_prompt: str, count: int = 3) -> str:
        """
        构建灵感生成器的用户消息部分
        
        只包含用户输入的数据，角色定义和工作流程在系统提示词中
        
        Args:
            custom_prompt: 用户输入的想法或关键词
            count: 需要生成的灵感数量，默认为3

        Returns:
            str: 构建好的用户消息
        """
        prompt = f"""请根据以下输入，生成 {count} 个网文灵感：

【用户输入】：{custom_prompt if custom_prompt else '（用户未输入，请随机生成）'}
"""
        return prompt
    
    @staticmethod
    def build_worldview_prompt(project: 'NovelProject', custom_prompt: Optional[str] = None) -> str:
        """
        构建世界观生成器的提示词
        
        Args:
            project: 项目对象（SQLAlchemy模型，包含完整的项目信息）
            custom_prompt: 自定义提示词
            
        Returns:
            str: 构建好的提示词
        """
        prompt = f"""# Role (角色设定)
你是一位金牌网文世界观架构师。你擅长构建逻辑严密、细节丰富，且能够完美支撑数百万字长篇连载的世界观。你深知网文世界观的核心不在于"有多宏大"，而在于"能产生多少冲突"和"是否能支撑主角的升级变强"。

# Context (背景)
我已构思好小说的灵感，现在需要你基于以下核心信息，搭建一套完整的世界观设定。

# Input Data (输入数据)
- **小说名称**：{project.name or '未命名'}
- **主题设定**：{project.theme or '未指定'}
- **小说类型**：{project.genre or '未指定'}
- **灵感详情描述**：{project.description or '未指定'}

# Task (任务)
请根据输入信息，构建一个结构化的世界观。重点在于：**社会阶级的矛盾、力量体系的成长性、以及资源分配的争夺逻辑**。

# Constraints (输出要求)
请严格按照以下Markdown格式输出。如果某模块确实不适用该类型，请填写"[该类型不适用]"。

## 1. 时代背景 (era_background)
- **当前纪元与氛围**：用一句话概括时代基调（如：灵气枯竭的末法时代、赛博义体泛滥的黑暗未来）。
- **关键历史节点**：列出3个影响当今世界格局的历史事件（作为背景伏笔）。
- **核心矛盾**：当前时代最大的社会危机或对立是什么？

## 2. 地理环境 (geography) (服务于地图换挡)
- **世界版图**：简述宏观布局（如：九大州、星际联邦四辖区），各区域的核心划分逻辑（如按势力范围、地理地貌、能量浓度划分）。
- **新手村 (开局地图)**：详细描述主角出发地点的环境、资源匮乏程度、潜在危机。
- **高级区域 (后期地图)**：列出1-2个高等级区域，作为主角中期的奋斗目标。
- **禁地/险地**：列出3个高风险高回报的特殊区域。

## 3. 社会结构与势力 (social_structure) (服务于冲突与打脸)
- **金字塔阶层**：描述社会的分层逻辑（如：血脉决定论、资产决定论、修为决定论）。
- **核心资源与经济**：
    - 通用货币/硬通货是什么？
    - 核心战略资源是什么（谁掌握了它谁就说了算）？
- **主要势力**：列出3个核心势力，需包含：立场（正/邪/混乱）、核心宗旨、与主角的潜在冲突点。

## 4. 内部逻辑规则 (internal_rules) (核心重点)
### 力量/修炼体系表格
根据小说类型选择对应方向展开，请用表格形式列出等级体系，确保成长逻辑清晰：

| 等级阶段 | 名称 | 核心能力特征 | 社会地位/待遇 | 晋升关键条件/瓶颈 |
| :--- | :--- | :--- | :--- | :--- |
| 1 (低) | [如：炼气] | [具体能力] | [底层/平民] | [需XX资源/资质] |
| 2 | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... |
| ... | ... | ... | ... | ... |
| Max (高) | [如：渡劫] | [具体能力] | [顶级/统治] | [需XX机缘/感悟] |

### 特殊规则与金手指适配
- **力量限制/代价**：使用力量的代价是什么（如：san值狂掉、消耗寿命、需要稀有矿石）？
- **克制关系**：是否存在属性/流派克制？（为战斗智斗提供空间）
- **金手指定位**：根据灵感详情，解释主角的金手指在这个规则体系下的"Bug"之处（为什么它能打破规则）。

## 5. 文化风俗与禁忌 (culture_customs) (服务于剧情钩子)
- **潜规则/禁忌**：列出2条这个世界的"铁律"或"禁忌"（主角打破这些禁忌将产生极大的戏剧冲突）。
- **信仰/价值观**：人们崇拜什么？鄙视什么？

## 6. 长线伏笔与扩展 (others) (服务于百万字连载)
- **世界终极秘密**：埋藏一个关于世界起源或真相的悬念（供大后期揭秘）。
- **规则漏洞**：当前世界体系中存在的逻辑漏洞或可以利用的灰色地带。
- **待扩展领域**：后期可以引入的新地图或新体系方向。

# Note (注意事项)
1.  **拒绝空洞形容词**：描述能力时，尽量具象化（例如：不要说"极强的破坏力"，要说"能一拳打碎十米厚的钢筋混凝土墙"）。
2.  **逻辑闭环**：资源分配必须解释得通——为什么强者不杀光弱者？为什么新手村还有活路？
3.  **适配爽文节奏**：等级划分要细致，保证主角在前期（前50-100章）有频繁的晋升感。
4.  **JSON输出**：最终输出必须是纯JSON格式，字段名必须与标题后的括号内的key完全一致。
5.  **各模块格式**：各个字段的value要求是Markdown格式，但尽量不要有标题行。


# Input (用户输入)
【用户的提示信息】：{custom_prompt or '无'}

"""
        return prompt
    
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