[下载最新完整中文报告](https://github.com/H8AB/software-market-research/releases/latest/download/report.zh-CN.html) · [中英文报告资料包](https://github.com/H8AB/software-market-research/releases/latest/download/market-research-reports.zip)

HTML 内置所有图表、截图、分析与来源，默认完整展示，支持离线阅读和打印。技能安装 ZIP 与报告资料包分别提供。

# Software Market Research

**帮助软件开发者决定：值不值得做；如果值得，怎么做。**

面向 Codex、Claude Code / Claude、WorkBuddy 的开源 Agent Skill。研究已有软件或待开发的产品，把需求、竞争、市场潜力和团队资源转成开发决策，输出简洁、图文结合的 HTML 报告。

**默认直接检索公开信息、完成分析并给结论。** 访谈、私有经营数据与后续实验是可选补充，出报告不以这些条件为前提。结论可以有明确适用条件，但不会把“还需要调研”当作全部交付。

[English](README.md) · [设计与路线（英文）](docs/PLAN.md) · [平台安装（英文）](docs/INSTALL.md) · [报告示例](examples/uptime-report/report.md) · [HTML 示例源码](examples/uptime-report/report.html)

## 报告回答什么

- **值不值得做**：进入下一阶段 / 先验证 / 调整方向 / 停止 / 证据不足，给出理由和反证。
- **为谁做**：具体使用者、付费者、任务、损失与购买触发。
- **凭什么赢**：直接竞品、相邻平台、开源或手工替代、切换成本与差异切入点。
- **能做多大**：有依据的市场基数、低中高情景、触达和交付能力；缺数据时明确保留未知。
- **怎么开始**：最小功能、定价假设、首批客户渠道、阶段验收与最低成本验证实验。

HTML 默认**图表和分析图解为主、文字为辅**：决策流程图、机会思维图、竞品证据矩阵和价格图；值得做时再给产品路线图。截图与插画放在补充证据中。每幅图只配短注，完整分析和来源附录直接显示，打印时保留。图片全部内嵌，可离线打开，无需外部字体、脚本或 CDN。

![公开资料示例报告预览](examples/report-preview.png)

## 快速使用

Python 3.9+ 只用于本地脚本；研究由宿主智能体及其搜索/浏览能力完成。无需本项目专属 API 密钥或付费服务。

```sh
git clone https://github.com/H8AB/software-market-research.git
cd software-market-research

# 安装到你选定的项目；已有同名技能时会拒绝覆盖
python3 tools/install.py codex --project /path/to/your-project
# Claude Code 使用：python3 tools/install.py claude --project /path/to/your-project
```

在目标项目开启新会话后，用自然语言调用：

> 使用 software-market-research，调研面向国内 10–50 人设计工作室的客户交付管理软件。我是两人开发团队，先判断值不值得做；如果值得，给最小版本、定价假设和首批客户路线。输出简洁、图文结合的中文 HTML 报告，详细证据放附录。

Codex 可用 `$software-market-research`；Claude Code 可用 `/software-market-research`。已有产品任务请提供公开链接与希望解决的市场决策；缺少内部经营数据时只分析公开信息，不猜收入和留存。

WorkBuddy 使用专用 ZIP；Claude 网页/支持技能的客户端使用 standard ZIP。参见 [安装说明](docs/INSTALL.md)，不要把 Claude Code 的本地文件夹安装当成 Claude 网页上传。

```sh
python3 tools/package_skill.py
# dist/software-market-research-0.6.1-standard.zip
# dist/software-market-research-0.6.1-workbuddy.zip
```

## 本地报告工具

```sh
# 新建空白研究任务；as-of 为用户当地日期
python3 skills/software-market-research/scripts/research.py init runs/my-market \
  --topic "软件类别" --stage idea --market "目标地区" --as-of 2026-11-28

# 智能体按证据约定填充 research.json，然后检查并导出
python3 skills/software-market-research/scripts/research.py validate runs/my-market/research.json
python3 skills/software-market-research/scripts/research.py render runs/my-market/research.json --out runs/my-market/report
```

生成 `report.html`、`report.md` 和 `evidence.csv`；原始 `research.json` 是证据索引。`visuals` 存放图解短注、竞品图片和有来源的价格点，图片路径相对 research.json 所在目录。输出目录若含同名文件会拒绝覆盖。`validate --strict` 会把警告视为失败；新建空任务出现警告是预期行为。

随包提供 AI 概念封面和统一图标；示例补有 4 张官网截图，逐张标明来源与日期。概念图不冒充产品界面。图片支持 PNG/JPEG/WebP，自定义插画可替换默认封面。格式见 [视觉内容约定](skills/software-market-research/references/evidence-contract.md)。

脚本**不会自行搜索网页或调用模型**。若宿主只能阅读文件，可以依照技能做文本报告；若无法联网，必须标记离线和资料缺口。

## 试跑案例

[网站监控市场决策示例](examples/uptime-scan.zh-CN.json) 读取了 20 个公开来源、覆盖 8 个产品。它不是完整市场调查，`demo: true`，结论是**不建议两人团队再做同质化通用监控产品**，并解释免费替代、差异和获客条件。报告保留历史用户需求、价格冲突和缺失的规模数据；更窄方向的实验只是可选后续。

```sh
python3 skills/software-market-research/scripts/research.py validate examples/uptime-scan.json --strict
python3 skills/software-market-research/scripts/research.py render examples/uptime-scan.json --out runs/example-report
# 用浏览器打开 runs/example-report/report.html
```

## 证据与边界

事实、估计、观点分开；结论区分 supported、hypothesis、unknown。每个支持性结论引用证据和来源。图中的数量只描述报告内容，不是市场置信度。

价格注明观察日、币种和计费方式；流量、stars、讨论数不直接换算收入。TAM/SAM 与本团队可触达的 SOM 分开；SOM 为指定期间末的 ARR，不是期间累计收入或净利润。没有合理基数就不填金额。

机械校验能发现坏引用、字段错误和部分不合理假设，不能证明网页真实、引用语义正确或市场结论成立。独立性、代表性和反证需要研究者判断。

## 当前验证情况

- 已在本机 Python 3.9 跑通公开资料示例、报告生成、项目安装及 ZIP 打包测试。
- Codex、Claude Code、Claude 上传方式和 WorkBuddy 元数据按官方文档适配；尚未在 WorkBuddy / Claude 客户端完成实际导入与研究验收。
- CI 覆盖 Linux / Windows、Python 3.9 / 3.12；结果以仓库 Actions 为准。
- [行为验收用例](tests/behavioral-cases.json) 用于在各平台检验研究质量；不属于已自动执行的模型评测。

```sh
python3 -m unittest discover -s tests -v
```

## 结构

```text
skills/software-market-research/  通用技能、方法、模板、报告工具
tools/                           项目安装与平台打包
examples/                        脱敏公开资料示例与生成报告
tests/                           工具测试与行为验收用例
docs/                            产品设计、平台适配、版本路线
```

欢迎提交实际使用案例、反例和平台兼容性反馈。请勿提交私有客户资料、API 密钥、付费原文或未获授权的数据。贡献方式见 [CONTRIBUTING.md](CONTRIBUTING.md)。

MIT License。研究方法和代码可复用；第三方来源内容仍适用其原有权利与使用条款。


v0.6.0 补充客户付费触发、迁移成本、竞争回应、渠道阻力、反证及条件路线。示例扩展至 8 个产品与 20 个来源；经济图表为显式假设下的生存门槛，不代表市场规模或收入预测。

## v0.6.0：可视化与决策深度

完整示例现有 19 个章节，新增来源集中度、判断状态、单账户贡献拆解、24 个月交付工时和累计预算曲线。市场筛选、风险链和策略对照采用不同结构；所有情景都标明假设，超容量后的路径以虚线展示。单月盈亏平衡与累计回本分别处理。

[下载中文 WorkBuddy 技能包](https://github.com/H8AB/software-market-research/releases/download/v0.6.1/software-market-research-0.6.1-workbuddy-zh.zip)，显示名为“软件市场决策分析”，默认中文，和开源主版本共用计算及导出代码。市场上传审核与宿主内实际研究验收是不同环节。

中文版 0.6.1 已于 2026 年 11 月 30 日提交 WorkBuddy 审核，名称为“软件市场决策分析”。平台提示预计 7 个工作日内出结果；目前尚未公开上架。[提交记录](platforms/workbuddy-zh/submission.json)。
