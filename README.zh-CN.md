# 软件市场分析专家

**帮开发者判断软件值不值得做，下一步怎么做。**

[English](README.md) · [按平台设置](docs/INSTALL.md) · [直接读中文示例](examples/uptime-report/report.zh-CN.md)

## 直接说出你的想法

> 我们两个人想做跨境电商退款对账工具。访谈了 8 家店，5 家每周手工核账，只有 1 家愿意试用。先做插件还是继续用表格验证？

先观察是否有反复发生的损失，再确认谁能批准付款。先给愿意试用的店铺做一次脱敏表格对账，比较漏单和耗时，再判断是否投入开发。完整报告还会区分每月收支转正和团队现有人手能否撑到回本。

也可以提供已有产品的公开链接。目标用户、地区和团队情况按需补充。在已打开本项目的智能体中，若尚未启用技能，可直接让它阅读 [SKILL.md](skills/software-market-research/SKILL.md) 后开始。在线调研需要宿主具备浏览能力。智能体负责收集证据、整理数据和生成报告。

**只想看效果**，直接用浏览器打开本地[中文版 HTML](examples/uptime-report/report.zh-CN.html) 或[英文版 HTML](examples/uptime-report/report.en.html)，无需安装。先看结论、适用范围和下一步。想复算时点“成本与假设”，想核对证据时点“来源”。

GitHub 上也可下载[发布版中文报告](https://github.com/H8AB/software-market-research/releases/latest/download/report.zh-CN.html)或[完整资料包](https://github.com/H8AB/software-market-research/releases/latest/download/market-research-reports.zip)。发布版可能早于本地示例，以报告顶部的研究日期为准。

## 报告回答什么

- **值不值得做**：进入下一阶段 / 先验证 / 调整方向 / 停止 / 证据不足，给出理由和反证。
- **为谁做**：具体使用者、付费者、任务、损失与购买触发。
- **凭什么赢**：直接竞品、相邻平台、开源或手工替代、切换成本与差异切入点。
- **能做多大**：有依据的市场基数、低中高情景、触达和交付能力；缺数据时明确保留未知。
- **怎么开始**：最小功能、定价假设、首批客户渠道、阶段验收与最低成本验证实验。

HTML 默认**图表和分析图解为主、文字为辅**：决策流程图、机会思维图、竞品证据矩阵和价格图；值得做时再给产品路线图。截图与插画放在补充证据中。每幅图只配短注，完整分析和来源附录直接显示，打印时保留。图片全部内嵌，可离线打开，无需外部字体、脚本或 CDN。

![公开资料示例报告预览](examples/report-preview.png)

## 在智能体中使用

> 使用 software-market-research，调研面向国内 10–50 人设计工作室的客户交付管理软件。我是两人开发团队，先判断值不值得做；如果值得，给最小版本、定价假设和首批客户路线。输出简洁、图文结合的中文 HTML 报告，详细证据放附录。

Codex 可用 `$software-market-research`，Claude Code 可用 `/software-market-research`，中文 WorkBuddy 版名为“软件市场分析专家”。首次设置只需选择对应平台，详见[安装说明](docs/INSTALL.md)。

运行 `python3 tools/package_workbuddy_zh.py`，只选输出指向的 `-share.zip`。若检测到旧包，请保留原件，改用 `--share --out runs/portable` 写入新目录。已有条目只能使用[原标识升级流程](docs/INSTALL.md#updating-an-existing-workbuddy-listing)生成并校验的 `-upgrade.zip`。不要从旧目录按文件名猜测用途。

## 可选的本地导出

[网站监控示例](examples/uptime-scan.zh-CN.json) 对照 25 个公开来源，比较 10 个方案。[复核记录](examples/uptime-validation.md)说明了哪些证据会改变结论。

已有完成的研究数据时，可以用 Python 3.9+ 一次校验并导出。

~~~sh
python3 skills/software-market-research/scripts/research.py render examples/uptime-scan.zh-CN.json --strict
~~~

打开输出中 `report` 指向的 HTML。重复运行会新建目录，保留旧报告。需要指定目录时加 `--out`。公开检索由智能体完成，脚本本身不会联网调研。

### 可选的命令行示例

[设计和路线](docs/PLAN.md) · [证据与图片约定](skills/software-market-research/references/evidence-contract.md) · [按平台安装](docs/INSTALL.md)

已有项目可直接跳过下载。新建研究目录时可指定地区和语言。

~~~sh
git clone https://github.com/H8AB/software-market-research.git
cd software-market-research
python3 skills/software-market-research/scripts/research.py init runs/my-market \
  --topic "客户交付软件" --stage idea --market "中国" --language zh
~~~

让智能体按证据约定填写 `research.json`，再用上面的 `render` 命令导出。需要单独校验时，运行 `python3 skills/software-market-research/scripts/research.py validate runs/my-market/research.json --strict`。草稿缺少证据时会报告警告。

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

[中文 WorkBuddy 版](platforms/workbuddy-zh/SKILL.md)默认用中文回答，和主版本共用计算及导出代码。
