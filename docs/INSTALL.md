# 平台安装与兼容性

核对日期：2026-11-28。以下为官方文档对齐和本地包检查，不代表全部客户端已完成实际验收。平台 UI、管理员权限与工具可用性可能不同。

## Codex

官方文档说明从项目 `.agents/skills` 等位置加载技能。本仓库安装器仅复制到所选项目，不修改全局设置。

```sh
python3 tools/install.py codex --project /path/to/project
```

结果为 `.agents/skills/software-market-research/SKILL.md` 及完整附属文件。新会话中使用 `$software-market-research` 或自然语言请求。[官方文档](https://learn.chatgpt.com/docs/build-skills)

## Claude Code

```sh
python3 tools/install.py claude --project /path/to/project
```

结果为 `.claude/skills/software-market-research/`。在目标项目开启新会话后，使用 `/software-market-research` 或自然语言。[官方文档](https://code.claude.com/docs/en/skills)

## Claude 网页及支持技能上传的客户端

执行 `python3 tools/package_skill.py`，在账户的技能上传界面上传 `dist/software-market-research-0.2.0-standard.zip` 并启用。ZIP 中只有一个顶层技能文件夹，包含 SKILL.md 和资源。

具体入口及能否创建技能取决于当前客户端和组织设置。Claude Code 本地文件夹与 Claude 网页账户技能是不同安装方式；不要仅复制到本地后期待网页发现它。[创建自定义技能](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)、[使用技能](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## WorkBuddy

使用 `dist/software-market-research-0.2.0-workbuddy.zip`。它在标准技能基础上增加官方文档要求的中英文展示名、描述、version、author，以及参考资料入口。

按当前客户端/开放平台提供的添加或上传自定义技能入口导入；若入口仅显示“创建技能”，按其当前流程操作，不假定存在某个未验证的本地技能路径。官方文档描述了技能市场、“添加技能—创建技能”和开放平台 ZIP 结构；本项目没有声称已进入官方市场。[WorkBuddy 官方文档](https://open.workbuddy.cn/docs/skill)

## 能力降级与验收

宿主需要可阅读技能资源和搜索/浏览公开来源；生成本地报告需要 Python 3.9+ 和文件写入。没有联网时只处理用户提供材料，标注 offline，不声称已核实当前产品状态。没有 Python 时依照同一方法输出文本，并说明未运行结构校验。

执行工具测试不证明宿主会自动发现技能、允许脚本执行或做出可靠市场判断。每个平台安装后运行 `tests/behavioral-cases.json` 中的真实任务并人工审查，记录平台版本、工具、日期、结果与缺口。

## 卸载

删除安装器输出的那个技能目录即可。安装器拒绝覆盖同名技能；升级前先保存自己的修改，再手动替换。它不会更改已有 AGENTS.md、CLAUDE.md、账号凭据或宿主权限设置。

## 格式依据

通用入口遵循 [Agent Skills 规范](https://agentskills.io/specification)。WorkBuddy 扩展只在构建时加入，避免平台字段污染通用入口。发布者信息表示本项目贡献者，不暗示平台官方背书。
