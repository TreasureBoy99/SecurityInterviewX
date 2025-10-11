<h1 align="center">
  SecurityInterviewX
</h1>
<h2 align="center">
  网安面试题总结 🚀
</h2>
<h3 align="center">
  一个全面的网络安全面试题总结项目，涵盖护网、渗透测试、红队、逆向工程、密码学、二进制安全、区块链安全、AI安全和云安全等多个领域的常见面试题目。✨
</h3>

---

## 项目特点

- **全面覆盖**：包含31个主要章节，涵盖网络安全各个细分领域
- **内容丰富**：收录数百道经典面试题，提供详细解答
- **结构清晰**：按领域分类，便于系统学习和查阅
- **持续更新**：定期更新最新面试题和技术动态

## 适用人群

- 准备网络安全相关岗位面试的求职者
- 希望系统学习网络安全知识的学生
- 网络安全从业人员查阅参考
- 参加护网行动、CTF比赛的选手

## 章节概览

- [1. 信息收集](Chapter1/README.md)
- [2. XSS](Chapter2/README.md)
- [3. CSRF](Chapter3/README.md)
- [4. SQL 注入](Chapter4/README.md)
- [5. 横向移动](Chapter5/README.md)
- [6. 中间件](Chapter6/README.md)
- [7. 蓝队防守](Chapter7/README.md)
- [8. 内网穿透](Chapter8/README.md)
- [9. 权限维持](Chapter9/README.md)
- [10. SSRF](Chapter10/README.md)
- [11. XXE](Chapter11/README.md)
- [12. 文件上传漏洞](Chapter12/README.md)
- [13. RCE](Chapter13/README.md)
- [14. 反序列化漏洞](Chapter14/README.md)
- [15. 权限提升](Chapter15/README.md)
- [16. 文件包含漏洞](Chapter16/README.md)
- [17. MongoDB 注入](Chapter17/README.md)
- [18. CORS](Chapter18/README.md)
- [19. 远控免杀](Chapter19/README.md)
- [20. PHP 代码审计](Chapter20/README.md)
- [21. JAVA 代码审计](Chapter21/README.md)
- [22. 操作系统](Chapter22/README.md)
- [23. 逆向破解](Chapter23/README.md)
- [24. 痕迹清除](Chapter24/README.md)
- [25. 钓鱼社工](Chapter25/README.md)
- [26. 二进制](Chapter26/README.md)
- [27. 密码学](Chapter27/README.md)
- [28. 区块链安全](Chapter28/README.md)
- [29. AI安全](Chapter29/README.md)
- [30. 云安全](Chapter30/README.md)
- [31. 其他安全问题](Chapter31/README.md)

## 使用方法

1. 直接浏览 `SUMMARY.md` 获取完整目录
2. 进入对应章节文件夹查看具体面试题
3. 使用提供的更新脚本自动维护项目结构

## 贡献指南

欢迎提交新的面试题或改进现有内容！您可以通过以下两种方式贡献：

### 通过 GitHub Issue 提交（推荐）
1. 点击仓库顶部的 **Issues** 标签
2. 点击 **New issue**
3. 选择 **提交面试题** 模板
4. 填写题目分类、标题和详细解答（支持Markdown格式）
5. 提交后，系统将自动：
   - 提取您的内容
   - 转换为标准Markdown格式
   - 生成对应章节的问题文件
   - 更新所有相关文档
   - 提交到主仓库

### 直接提交代码
1. 在对应章节文件夹中创建新的题目文件（如 `Chapter1/1-29.md`）
2. 运行更新脚本自动更新目录和导航文件
3. 确保文件名格式统一，便于脚本识别

## 更新维护

项目提供了自动更新脚本，可以根据新增的面试题自动更新：
- 主目录 `SUMMARY.md`
- 各章节的导航文件 `README.md`
- 项目主 `README.md`

请参考脚本使用说明了解具体操作方法。

## 更新日志

详细的更新内容请查看 [CHANGELOG.md](CHANGELOG.md)