#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
网安面试题项目自动更新脚本

功能：
1. 扫描所有章节文件夹中的面试题文件
2. 更新各章节的README.md导航文件
3. 更新主SUMMARY.md文件
4. 更新项目根目录的README.md章节列表

使用方法：
    python update_readmes.py
"""

import os
import re
import sys
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).parent

# 章节标题映射
CHAPTER_TITLES = {
    "Chapter1": "1. 信息收集",
    "Chapter2": "2. XSS",
    "Chapter3": "3. CSRF",
    "Chapter4": "4. SQL 注入",
    "Chapter5": "5. 横向移动",
    "Chapter6": "6. 中间件",
    "Chapter7": "7. 蓝队防守",
    "Chapter8": "8. 内网穿透",
    "Chapter9": "9. 权限维持",
    "Chapter10": "10. SSRF",
    "Chapter11": "11. XXE",
    "Chapter12": "12. 文件上传漏洞",
    "Chapter13": "13. RCE",
    "Chapter14": "14. 反序列化漏洞",
    "Chapter15": "15. 权限提升",
    "Chapter16": "16. 文件包含漏洞",
    "Chapter17": "17. MongoDB 注入",
    "Chapter18": "18. CORS",
    "Chapter19": "19. 远控免杀",
    "Chapter20": "20. PHP 代码审计",
    "Chapter21": "21. JAVA 代码审计",
    "Chapter22": "22. 操作系统",
    "Chapter23": "23. 逆向破解",
    "Chapter24": "24. 痕迹清除",
    "Chapter25": "25. 钓鱼社工",
    "Chapter26": "26. 二进制",
    "Chapter27": "27. 密码学",
    "Chapter28": "28. 区块链安全",
    "Chapter29": "29. AI安全",
    "Chapter30": "30. 云安全",
    "Chapter31": "31. 其他安全问题"
}

def get_chapter_number(chapter_dir):
    """从章节目录名提取章节号"""
    # 确保chapter_dir是字符串
    chapter_dir_str = str(chapter_dir)
    match = re.search(r'Chapter(\d+)', chapter_dir_str)
    return int(match.group(1)) if match else 0

def get_question_number(question_file):
    """从问题文件名提取问题号"""
    match = re.search(r'(\d+)-(\d+)\.md', question_file)
    if match:
        return (int(match.group(1)), int(match.group(2)))
    return (0, 0)

def get_question_title(file_path):
    """从问题文件中提取标题"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            first_line = f.readline().strip()
            # 尝试提取Markdown标题
            if first_line.startswith('#'):
                return first_line.lstrip('# ').strip()
            # 如果没有找到标题，尝试从文件名生成
            file_name = os.path.basename(file_path)
            match = re.search(r'(\d+)-(\d+)\.md', file_name)
            if match:
                chapter_num, question_num = match.groups()
                return f"{chapter_num}.{question_num} 问题"
    except Exception as e:
        print(f"读取文件标题时出错 {file_path}: {e}")
    # 默认返回文件名
    return os.path.basename(file_path)

def update_chapter_readme(chapter_dir, chapter_title, questions):
    """更新章节的README.md文件"""
    readme_path = chapter_dir / "README.md"
    
    # 构建问题列表Markdown
    questions_md = []
    for q_file, q_title in questions:
        q_num = os.path.splitext(q_file)[0]
        questions_md.append(f"- [{q_title}]({q_file})")
    
    # 构建README内容
    questions_content = '\n'.join(questions_md)
    readme_content = f"""# {chapter_title}

本章节汇总了{chapter_title[3:]}相关的面试题目。

## 面试题目列表

{questions_content}

[返回总目录](../SUMMARY.md)
[返回项目主页](../README.md)
"""
    
    # 写入README文件
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print(f"已更新 {readme_path}")

def update_summary(chapters_info):
    """更新SUMMARY.md文件"""
    summary_path = BASE_DIR / "SUMMARY.md"
    
    # 构建SUMMARY内容
    summary_content = ["# 目录"]
    
    # 按章节号排序
    sorted_chapters = sorted(chapters_info.items(), key=lambda x: get_chapter_number(x[0]))
    
    for chapter_dir, (chapter_title, questions) in sorted_chapters:
        chapter_name = os.path.basename(str(chapter_dir))
        summary_content.append(f"- [{chapter_title}]({chapter_name}/README.md)")
        
        # 添加问题列表到SUMMARY
        for q_file, q_title in questions:
            summary_content.append(f"  - [{q_title}]({chapter_name}/{q_file})")
    
    # 写入SUMMARY文件
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(summary_content))
    
    print(f"已更新 {summary_path}")

def update_root_readme(chapters_info):
    """更新项目根目录的README.md文件"""
    readme_path = BASE_DIR / "README.md"
    
    # 读取现有README内容
    try:
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        # 如果文件不存在，创建一个基本模板
        content = """# 网安面试题总结

这是一个全面的网络安全面试题总结项目，涵盖护网、渗透测试、红队、逆向工程、密码学、二进制安全、区块链安全、AI安全和云安全等多个领域的常见面试题目。

## 项目特点

- **全面覆盖**：包含多个主要章节，涵盖网络安全各个细分领域
- **内容丰富**：收录数百道经典面试题，提供详细解答
- **结构清晰**：按领域分类，便于系统学习和查阅
- **持续更新**：定期更新最新面试题和技术动态

## 适用人群

- 准备网络安全相关岗位面试的求职者
- 希望系统学习网络安全知识的学生
- 网络安全从业人员查阅参考
- 参加护网行动、CTF比赛的选手

## 章节概览

## 使用方法

1. 直接浏览 `SUMMARY.md` 获取完整目录
2. 进入对应章节文件夹查看具体面试题
3. 使用提供的更新脚本自动维护项目结构

## 贡献指南

欢迎提交新的面试题或改进现有内容！请按照以下步骤进行：

1. 在对应章节文件夹中创建新的题目文件（如 `Chapter1/1-29.md`）
2. 运行更新脚本自动更新目录和导航文件
3. 确保文件名格式统一，便于脚本识别

## 更新维护

项目提供了自动更新脚本，可以根据新增的面试题自动更新：
- 主目录 `SUMMARY.md`
- 各章节的导航文件 `README.md`
- 项目主 `README.md`

请参考脚本使用说明了解具体操作方法。"""
    
    # 按章节号排序
    sorted_chapters = sorted(chapters_info.items(), key=lambda x: get_chapter_number(x[0]))
    
    # 构建章节列表Markdown
    chapters_md = []
    for chapter_dir, (chapter_title, _) in sorted_chapters:
        chapter_name = os.path.basename(str(chapter_dir))
        chapters_md.append(f"- [{chapter_title}]({chapter_name}/README.md)")
    
    # 替换章节概览部分
    chapters_overview = '## 章节概览\n\n' + '\n'.join(chapters_md)
    
    # 使用正则表达式替换章节概览
    if '## 章节概览\n' in content:
        content = re.sub(r'## 章节概览\\n.*?(?=## |$)', chapters_overview + '\n\n', content, flags=re.DOTALL)
    else:
        # 如果没有章节概览部分，添加到适当位置
        content = content.replace('## 适用人群\n', f'## 适用人群\n\n{chapters_overview}\n\n')
    
    # 更新项目特点中的章节数量
    chapter_count = len(chapters_info)
    content = re.sub(r'包含\d+个主要章节', f'包含{chapter_count}个主要章节', content)
    
    # 确保README中有更新日志链接
    if '## 更新日志\n' not in content:
        if '## 更新维护\n' in content:
            content = content.replace('## 更新维护\n', '## 更新维护\n\n## 更新日志\n\n详细的更新内容请查看 [CHANGELOG.md](CHANGELOG.md)\n\n')
        else:
            content += '\n\n## 更新日志\n\n详细的更新内容请查看 [CHANGELOG.md](CHANGELOG.md)'
    
    # 写入README文件
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"已更新 {readme_path}")

def update_index_html(chapters_info):
    """更新docs/index.html文件，生成章节链接"""
    index_path = BASE_DIR / "docs" / "index.html"
    
    # 按章节号排序
    sorted_chapters = sorted(chapters_info.items(), key=lambda x: get_chapter_number(x[0]))
    
    # 生成章节链接HTML
    chapter_links = []
    for chapter_dir, (chapter_title, _) in sorted_chapters:
        chapter_name = os.path.basename(str(chapter_dir))
        chapter_links.append(f'<div class="chapter-item"><a href="../{chapter_name}/README.md" class="chapter-link">{chapter_title}</a></div>')
    
    # 读取现有index.html内容
    try:
        with open(index_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 替换章节链接部分
        chapter_links_html = '\n        '.join(chapter_links)
        content = re.sub(r'<div class="chapters">\n        <!--.*?-->\n        <!--.*?-->\n    </div>', 
                        f'<div class="chapters">\n        {chapter_links_html}\n    </div>', 
                        content, flags=re.DOTALL)
        
        # 写入更新后的内容
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"已更新 {index_path}")
    except Exception as e:
        print(f"更新index.html时出错: {e}")

def main():
    """主函数"""
    print("开始更新网安面试题项目文档...")
    
    # 获取所有章节目录
    chapter_dirs = [d for d in BASE_DIR.iterdir() if d.is_dir() and d.name.startswith('Chapter')]
    
    # 收集各章节信息
    chapters_info = {}
    
    for chapter_dir in chapter_dirs:
        chapter_name = chapter_dir.name
        chapter_title = CHAPTER_TITLES.get(chapter_name, chapter_name)
        
        # 获取所有问题文件（按数字顺序排序）
        question_files = []
        for file in chapter_dir.iterdir():
            if file.suffix == '.md' and file.name != 'README.md':
                question_files.append(file)
        
        # 按问题号排序
        question_files.sort(key=lambda f: get_question_number(f.name))
        
        # 获取问题标题
        questions = []
        for q_file in question_files:
            q_title = get_question_title(q_file)
            questions.append((q_file.name, q_title))
        
        # 存储章节信息
        chapters_info[chapter_dir] = (chapter_title, questions)
        
        # 更新章节README
        update_chapter_readme(chapter_dir, chapter_title, questions)
    
    # 更新SUMMARY.md
    update_summary(chapters_info)
    
    # 更新根目录README.md
    update_root_readme(chapters_info)
    
    # 更新index.html
    update_index_html(chapters_info)
    
    print("\n所有文档更新完成！")

if __name__ == "__main__":
    main()