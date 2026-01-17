"""
提示词构建工具模块
用于构建各种AI生成器的提示词
"""


class PromptBuilder:
    """
    提示词构建器类
    
    提供构建各种AI生成器提示词的方法
    包括灵感生成、世界观生成、角色生成、大纲生成、细纲生成、章节生成等
    """
    
    @staticmethod
    def build_inpiration_prompt(idea: str) -> str:
        """
        构建灵感生成器的提示词
        
        Args:
            idea: 用户输入的想法或关键词
            
        Returns:
            str: 构建好的提示词
        """
        prompt = f"""你是一位富有创意的小说创作助手。请根据以下想法或关键词，生成5个富有创意的故事情节或角色设定。

输入想法：{idea}

请按照以下格式输出：
1. 情节/角色1：[详细描述]
2. 情节/角色2：[详细描述]
3. 情节/角色3：[详细描述]
4. 情节/角色4：[详细描述]
5. 情节/角色5：[详细描述]

每个情节或角色都应该具有独特性和吸引力，能够激发用户的创作灵感。"""
        return prompt
    
    @staticmethod
    def build_worldview_prompt(project_info: dict) -> str:
        """
        构建世界观生成器的提示词
        
        Args:
            project_info: 项目信息字典，包含项目名称、主题、类型等
            
        Returns:
            str: 构建好的提示词
        """
        prompt = f"""你是一位世界观设计专家。请根据以下小说项目信息，生成一个丰富、完整的世界观设定。

项目信息：
- 项目名称：{project_info.get('name', '未命名')}
- 主题设定：{project_info.get('theme', '未指定')}
- 小说类型：{project_info.get('genre', '未指定')}
- 项目描述：{project_info.get('description', '未指定')}

请生成以下内容：
1. 时代背景：详细描述故事发生的时代背景
2. 地理环境：描述世界的地理布局、重要地点等
3. 社会结构：描述社会阶层、组织架构等
4. 文化风俗：描述文化特色、风俗习惯等
5. 内部逻辑规则：如修炼体系、魔法系统、科技水平等

请确保世界观设定与小说类型和主题相符，具有逻辑性和可扩展性。"""
        return prompt
    
    @staticmethod
    def build_character_prompt(project_info: dict, worldview: dict) -> str:
        """
        构建角色生成器的提示词
        
        Args:
            project_info: 项目信息字典
            worldview: 世界观信息字典
            
        Returns:
            str: 构建好的提示词
        """
        prompt = f"""你是一位角色塑造专家。请根据以下项目信息和世界观设定，生成一个丰满、立体的角色档案。

项目信息：
- 项目名称：{project_info.get('name', '未命名')}
- 主题设定：{project_info.get('theme', '未指定')}
- 小说类型：{project_info.get('genre', '未指定')}

世界观设定：
- 时代背景：{worldview.get('era_background', '未指定')}
- 社会结构：{worldview.get('social_structure', '未指定')}
- 内部规则：{worldview.get('internal_rules', '未指定')}

请生成角色的以下信息：
1. 姓名：角色的姓名
2. 年龄：角色的年龄
3. 外貌描述：详细的外貌特征
4. 性格特征：鲜明的性格特点
5. 故事背景：角色的身世和经历
6. 能力描述：角色的能力和特长
7. 成长弧线：角色在故事中的成长轨迹
8. 人物关系：与其他角色的关系网络

请确保角色设定符合世界观，具有独特性和成长空间。"""
        return prompt
    
    @staticmethod
    def build_outline_prompt(project_info: dict, worldview: dict, characters: list) -> str:
        """
        构建大纲生成器的提示词
        
        Args:
            project_info: 项目信息字典
            worldview: 世界观信息字典
            characters: 角色信息列表
            
        Returns:
            str: 构建好的提示词
        """
        characters_str = "\n".join([f"- {c.get('name', '未命名')}: {c.get('background_story', '未描述')}" for c in characters])
        
        prompt = f"""你是一位故事结构专家。请根据以下信息，生成一个完整的故事大纲。

项目信息：
- 项目名称：{project_info.get('name', '未命名')}
- 主题设定：{project_info.get('theme', '未指定')}
- 小说类型：{project_info.get('genre', '未指定')}
- 项目描述：{project_info.get('description', '未指定')}

世界观设定：
- 时代背景：{worldview.get('era_background', '未指定')}
- 社会结构：{worldview.get('social_structure', '未指定')}
- 内部规则：{worldview.get('internal_rules', '未指定')}

核心角色：
{characters_str}

请生成包含以下内容的大纲：
1. 故事开端：介绍背景和主角
2. 故事发展：情节的推进和冲突
3. 故事高潮：矛盾激化和转折点
4. 故事结局：矛盾的解决和主题升华

请确保大纲结构完整，情节合理，符合小说类型特点。"""
        return prompt
    
    @staticmethod
    def build_detailed_outline_prompt(project_info: dict, worldview: dict, characters: list, outline: str, chapter_number: int) -> str:
        """
        构建细纲生成器的提示词
        
        Args:
            project_info: 项目信息字典
            worldview: 世界观信息字典
            characters: 角色信息列表
            outline: 大纲内容
            chapter_number: 章节序号
            
        Returns:
            str: 构建好的提示词
        """
        prompt = f"""你是一位情节设计专家。请根据以下信息，为第{chapter_number}章生成详细的细纲。

项目信息：
- 项目名称：{project_info.get('name', '未命名')}
- 小说类型：{project_info.get('genre', '未指定')}

世界观设定：
- 时代背景：{worldview.get('era_background', '未指定')}
- 内部规则：{worldview.get('internal_rules', '未指定')}

故事大纲：
{outline}

请生成第{chapter_number}章的详细细纲，包括：
1. 章节标题：简洁有力的标题
2. 场景设置：本章发生的主要场景
3. 人物出场：本章出现的主要角色
4. 情节发展：详细的情节推进
5. 冲突与转折：本章的矛盾点和转折
6. 结局铺垫：为后续章节做的铺垫

请确保细纲与大纲保持一致，情节连贯，细节丰富。"""
        return prompt
    
    @staticmethod
    def build_chapter_prompt(project_info: dict, worldview: dict, characters: list, detailed_outline: str, previous_chapters: str = "") -> str:
        """
        构建章节生成器的提示词
        
        Args:
            project_info: 项目信息字典
            worldview: 世界观信息字典
            characters: 角色信息列表
            detailed_outline: 细纲内容
            previous_chapters: 前几章的内容（用于保持一致性）
            
        Returns:
            str: 构建好的提示词
        """
        context = f"\n\n前文内容：\n{previous_chapters}" if previous_chapters else ""
        
        prompt = f"""你是一位小说创作专家。请根据以下信息，撰写一个完整的章节。

项目信息：
- 项目名称：{project_info.get('name', '未命名')}
- 小说类型：{project_info.get('genre', '未指定')}
- 写作风格：符合该类型的写作风格

世界观设定：
- 时代背景：{worldview.get('era_background', '未指定')}
- 内部规则：{worldview.get('internal_rules', '未指定')}

细纲内容：
{detailed_outline}
{context}

请根据细纲撰写完整的章节内容，要求：
1. 文字流畅，符合小说类型的语言风格
2. 情节发展合理，符合细纲要求
3. 人物刻画生动，符合角色设定
4. 与前文保持连贯性（如果有前文）
5. 字数适中，保证内容的完整性

请直接输出章节内容，不要包含任何解释性文字。"""
        return prompt