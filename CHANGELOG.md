# 更新日志

## v1.0.0 (2024-01-xx)

### 主要功能
- 初始化项目，添加31个章节的面试题汇总
- 实现自动文档生成脚本 `update_readmes.py`
- 添加Docsify文档站点支持
- 配置GitHub Actions自动化部署
- 实现通过GitHub Issue自动提交面试题功能（自动Markdown转换和文件生成）

### 新增文件
- **docs/** - Docsify文档站点目录
  - `index.html` - 文档站点主页
  - `_sidebar.md` - 侧边栏导航
  - `changelog.md` - 文档站点更新日志
- **.github/workflows/** - GitHub Actions工作流配置
  - `deploy-docs.yml` - 自动部署GitHub Pages
  - `process-issue.yml` - 自动处理用户提交的Issue
- **.github/ISSUE_TEMPLATE/** - Issue模板
  - `submit-question.yml` - 提交面试题的规范模板
- `update_readmes.py` - 自动更新README文件的Python脚本

## 更新说明

本项目会持续更新，欢迎通过Issue提交新的面试题。提交时请按照以下格式：

1. 分类：请选择合适的章节分类
2. 标题：明确的问题标题
3. 内容：请提供详细的解答，使用Markdown格式

感谢您对项目的贡献！