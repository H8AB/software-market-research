# 网站监控市场：完整进入决策报告

2026-12-20 · 全球英语开发者市场（未按国家细分） · idea · complete · live

演示案例：仅用于验证技能与报告流程，不是完整市场调查。

## 决策建议

stop: 在两人团队没有自有渠道的前提下，暂停通用监控开发。已有免费检测和客户报告，尚无明确切换理由。同一客户双平台月报仍是待研究问题，未核实单独付费或可触达买方基数。

依据结论：C2, C7, C8, C11, C14, C16, C19, C20

## 范围与假设

- 付费者：独立开发者、小型 SaaS 团队及网站代管代理商；各段购买者不同（分析分组）
- 任务：在服务故障时及时获知，并向客户解释服务状态
- 决策问题：两人团队能否切入通用监控、代理商监控或更窄的集成工作流？
- 定向公开资料研究；未登录实测产品，未获取私人经营数据。
- 定向抽查 10 款产品、4 个厂商案例（含 1 个关联案例）、3 个讨论串、1 条评价、1 个服务报价及 1 份厂商监测样本。样本不具代表性。
- 假设两位创始人没有自有渠道；经济测算使用规划输入，不是已观测经营数据。
- 目标客群、团队规模和拟议切入点都是本示例的研究假设。

## 市场需求

\[C1\] supported · low — Uptime Kuma 一个讨论串提出朋友共管服务时限制编辑权限。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

请求与表态同源，作者未描述代理商购买决策。 / 不能从角色权限或表态推断报告需求与付费。

证据：E5, E17

\[C9\] supported · low — 一个厂商案例将漏报的 API 故障与采用监控联系起来。 [S12](<https://betterstack.com/customers/clearmyinbox/>)

厂商选例无法识别典型行为或因果效应。 / 延迟发现是可能诱因，预算仍未知。

证据：E15

\[C10\] supported · low — 两条 Uptime Kuma 请求分别涉及角色与多地探针接入同一系统。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

均为同一项目 2021 年的请求。 / 区分探针地点、厂商数量和客户汇报。

证据：E5, E14

\[C18\] supported · medium — 自动化与整合是公开案例中的采用理由，但不证明新的汇报附加层具有需求。 [S15](<https://www.checklyhq.com/pricing/>) [S16](<https://www.checklyhq.com/case-study/truelayer/>) [S17](<https://www.checklyhq.com/case-study/consensys/>)

供应商发布的案例，结果未经独立核实。 / 对比真实流程及工具整合替代方案。

证据：E23, E24, E25

\[C20\] unknown · low — 同一客户双平台报告的频率、可节省工时和独立付费意愿均未知。 [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

提问、评论和服务包涉及不同任务。没有独立购买记录。 / 不能推断已验证的付费需求或可获市场。

证据：E30, E32, E33

\[C21\] supported · medium — Oh Dear 报告的 2026 年 1–11 月受监测样本故障时长中位数为 1.9 分钟。 [S19](<https://ohdear.app/uptime-statistics>)

单一厂商数据，故障时长、受影响站点与在线时间分母不同。 / 不推算全网站点、避免损失或收入。

证据：E27, E34

## 竞争情况

\[C2\] supported · medium — 样本中的免费托管档和自托管方案覆盖基础检测。 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

多家产品公开页面交叉显示替代路径；未测试体验、可靠性或市场份额。 / 先证明迁移理由和工作流差异。

证据：E1, E2, E4, E8, E26

\[C8\] supported · medium — Oh Dear 提供分站点授权与带署名月报。UptimeRobot 列出白标状态页。 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

两家官方说明涉及不同交付物。 / 分别核实交付物和品牌要求。

证据：E9, E10, E11, E22

\[C16\] hypothesis · low — 对于缺少渠道优势的两人团队，公开证据更支持停止通用复制品，只进一步审查边界明确的集成机会。 [S1](<https://uptimerobot.com/pricing/>) [S4](<https://github.com/louislam/uptime-kuma>) [S6](<https://ohdear.app/for/web-agencies>) [S8](<https://uptimerobot.com/agency/>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

已有供给提高切换门槛，团队产能和渠道条件仍是假设。 / 明确买方、增量价值和可行渠道后再评估。

证据：E1, E4, E9, E11, E16, E29, E31

\[C17\] supported · medium — Instatus Starter 列出 5 名团队成员与 2 名值班人员。 [S9](<https://instatus.com/pricing>)

同一套餐对照表列出两项配额。 / 按实际值班人数核价。

证据：E12

\[C19\] supported · medium — MainWP 与 WP Client Reports 均列出外部监控集成和品牌客户报告。 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

两份产品说明可核对宣称覆盖范围。 / 须核实同时汇总能力，才能判定空白。

证据：E29, E31

## 市场潜力

\[C3\] supported · medium — 公开套餐按检测频率、配额和团队权限分档。 [S1](<https://uptimerobot.com/pricing/>) [S3](<https://www.openstatus.dev/pricing>) [S9](<https://instatus.com/pricing>)

多家公开定价支持商业供给结构；对新进入者潜力的判断是分析推断，不是收入事实。 / 不以现成套餐价格乘以任意行业人数；先判断自己能服务的具体细分。

证据：E1, E3, E7, E12, E20

\[C7\] unknown · low — 未获得合资格付费账户、转化和留存基数，无法可靠计算本细分的 TAM/SAM/SOM。

本次采样未取得足够的规模输入。 / 规模金额保留未知，不妨碍基于竞争格局给出当前方向建议。

证据：

\[C12\] supported · medium — 定价单位包括网站、响应者许可和受众配额；只比每监控单价会遗漏客户真实账单。 [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

计费单位可识别，等价配置总价未知。 / 按固定工作量核价后再比较成本。

证据：E13, E19, E22

\[C14\] hypothesis · low — 若同一客户必须保留两个监控平台，代理商可能看重统一口径的月报。 [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

历史问题涉及两组站点，现有工具列出集成，统一工具也可能消除任务。 / 对照原生导出核查同一账期、缺失数据和客户隔离。

证据：E10, E25, E29, E30, E31, E32

## 分发与获客

\[C4\] hypothesis · low — 开发者社区与模板集成可能是首批触达渠道。

尚未测量渠道规模、获客成本或转化率。 / 访谈与小规模分发实验后才估计可触达账户。

证据：

\[C13\] supported · low — 一位创始人提及同行状态页。两家厂商设有代理商方案。 [S12](<https://betterstack.com/customers/clearmyinbox/>) [S8](<https://uptimerobot.com/agency/>) [S6](<https://ohdear.app/for/web-agencies>)

一次发现路径缺少转化分母。 / 获客成本和合格触达量保留未知。

证据：E15, E11, E9

## 风险

\[C5\] hypothesis · low — 以低价作为唯一差异可能不足以驱动迁移；自托管用户也可能优先选择自行维护。 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>)

由免费及自托管替代推导的风险，未通过买家访谈证实。 / 实验必须询问切换成本、数据控制与预算。

证据：E1, E2, E4

\[C6\] supported · medium — 定价页文字不足以确认哪些 SSL 检测免费。 [S1](<https://uptimerobot.com/pricing/>)

直接读取同一页面发现冲突；保留未知而未自行裁定。 / 比较关键功能前核实当前套餐。

证据：E6

\[C11\] hypothesis · low — 告警质量与权限变更可能持续消耗工程时间。 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

一次事故和一个项目依赖不能提供工时分布。 / 分别估算告警与报告成本。

证据：E16, E17

\[C15\] hypothesis · low — 上游新功能或套装供应商可能抹平薄层附加功能优势；不宜仅靠权限功能立项。 [S7](<https://ohdear.app/features/client-reporting>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S3](<https://www.openstatus.dev/pricing>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

相邻产品已捆绑部分功能，未来路线和时间未知。 / 检查一次原生导出是否会消除优势。

证据：E10, E17, E20, E29, E31

## 竞品与替代方案

### UptimeRobot · direct

通用外部可用性监控与状态页

2026-12-20：免费 USD 0；Solo 同页年费对比为 USD 108/年。动态套餐可能变更，未核实税费。 [S1](<https://uptimerobot.com/pricing/>) [S8](<https://uptimerobot.com/agency/>)

- 免费 SSL 的页面口径冲突待确认；未进行登录试用或可靠性测试。

### Better Stack · adjacent

包含监控与事件处理的更广平台

Better Stack Responder 每许可月付 34 美元，年付月均 29 美元。 监控额度和附加项需另算。 [S2](<https://betterstack.com/pricing>)

- 未计算特定团队配置的完整成本。

### OpenStatus · direct

监控与状态页

2026-12-20：Starter USD 30/月（月付）或 USD 300/年（年付）。不含未核实税费和附加费用。 [S3](<https://www.openstatus.dev/pricing>)

- 实际告警质量、支持响应和目标客户留存未知。

### Uptime Kuma · substitute

自行部署的开源监控替代方案

2026-12-20：开源软件；自有基础设施和运维总成本未知，不能视为零总成本。 [S4](<https://github.com/louislam/uptime-kuma>)

- 没有部署；历史功能请求不能证明当前版本缺少该功能。

### Oh Dear · direct

代理商运营：网站健康、客户访问和报告。

按网站数分档；本次未核实具体配置的金额。 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S14](<https://ohdear.app/pricing>)

- 未验证混合供应商汇总能力和实现质量。

### Instatus · direct

监控、状态页和值班组合。

Instatus 免费档列出 15 个监控、5 名团队成员、2 名值班人员。Pro 每团队按月 20 美元，年付月均 15 美元。 [S9](<https://instatus.com/pricing>)

- 核对页首及年付对照，未核实附加费用与结算。

### Atlassian Statuspage · adjacent

事故沟通和受众控制。

公开页 Hobby 为 29 美元/月，观察于 2026-12-20；不是等价监控套装。 [S10](<https://www.atlassian.com/software/statuspage/pricing>)

- 未测试订阅者迁移和完整配置费用。

### Checkly · adjacent

代码化 API 与浏览器工作流。

按运行量及套餐配额，完整配置成本未核实。 [S15](<https://www.checklyhq.com/pricing/>)

- 未测试可比总成本与实际使用体验。

### MainWP · adjacent

WordPress 站点代管及报告

免费监控插件，Pro Reports 属于 MainWP Pro，组合总价未知。 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

- 未确认同一客户报告可同时导入多个来源。

### WP Client Reports · adjacent

带监控集成的 WordPress 定时报告

Lite 与 Pro 分档。定时和集成列入 Pro，总价未核实。 [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

- 开发者说明，未证实同时对账。

未建立量化市场模型；参见未知项。

## 深度分析与条件

现有 WordPress 汇报流程是开发新工具的主要反证。集成已有文档，使用后是否仍反复产生高成本缺口尚未核实。

### 客户与付费触发

- name: 个人 / 兴趣项目
- buyer: 使用者即维护者；预算未核实
- trigger: 故障被发现得太晚
- workaround: 免费 SaaS 或自托管检测
- paid switch: 需要证明基础告警之外有高代价未满足任务
- verdict: 不靠更低价格进入：现金价格下限已为零。

Claims: C2, C9 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S12](<https://betterstack.com/customers/clearmyinbox/>)

- name: 小型 SaaS 团队
- buyer: 研发负责人；预算审批人可能不同
- trigger: 面向客户的故障与协作负担
- workaround: 监控、事故平台与状态页组合
- paid switch: 减少漏报或操作负担，收益覆盖迁移成本
- verdict: 仅功能齐平不足：还需迁移信任、历史和告警路由。

Claims: C9, C11, C12 [S12](<https://betterstack.com/customers/clearmyinbox/>) [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

- name: 代理商 / 代管客户
- buyer: 潜在买方为代理商负责人，预算未证实
- trigger: 客户组合增长，权限与报告工作重复
- workaround: 原生报告、WordPress 插件或手动导出
- paid switch: 同一客户要求保留两家平台，复核后仍有可量化节省
- verdict: 仅定位代理商不够；窄集成方向仍是假设。

Claims: C8, C14, C19, C20 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

### 竞争结构

- name: UptimeRobot
- wins on: 免费入口与代理商升级
- switching cost: 监控、告警路由、页面链接
- entrant response: 降价本身缺少迁移收益

Claims: C2, C8 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

- name: Better Stack
- wins on: 监控与事故响应相连
- switching cost: 值班规则与事故处理流程
- entrant response: 避免替换整套运行体系

Claims: C11, C12 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

- name: OpenStatus
- wins on: 团队协作与地区检测选项
- switching cost: 通知配置与历史数据
- entrant response: 仅团队或私有检测不新颖

Claims: C3, C15 [S1](<https://uptimerobot.com/pricing/>) [S3](<https://www.openstatus.dev/pricing>) [S9](<https://instatus.com/pricing>) [S7](<https://ohdear.app/features/client-reporting>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

- name: Uptime Kuma
- wins on: 自托管控制与开源入口
- switching cost: 本地数据与维护偏好
- entrant response: 探针请求不能验证 SaaS 付费意愿

Claims: C2, C10, C15 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>) [S7](<https://ohdear.app/features/client-reporting>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

- name: Oh Dear
- wins on: 代理商报告与客户隔离组合
- switching cost: 客户设置、报告历史与信任
- entrant response: 直接削弱最直观的代理商切口

Claims: C8 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

- name: Instatus
- wins on: 监控、沟通、值班组合
- switching cost: 公开页、订阅者、通知路径
- entrant response: 更轻界面须带来具体流程收益

Claims: C17 [S9](<https://instatus.com/pricing>)

- name: Atlassian Statuspage
- wins on: 受众控制与分档治理
- switching cost: 订阅列表、域名与流程
- entrant response: 状态页的替换成本不止界面

Claims: C12 [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

- name: Checkly
- wins on: 开发流程与自动化配置
- switching cost: 代码、告警路由与运营责任
- entrant response: 通用自动化或 AI 包装不足以差异化

Claims: C18 [S15](<https://www.checklyhq.com/pricing/>) [S16](<https://www.checklyhq.com/case-study/truelayer/>) [S17](<https://www.checklyhq.com/case-study/consensys/>)

- name: MainWP
- wins on: WordPress 站点代管及报告
- switching cost: 已有站点清单与报告模板
- entrant response: 核查同一报告能否合并两家来源

Claims: C19, C14 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

- name: WP Client Reports
- wins on: 带监控集成的 WordPress 定时报告
- switching cost: 客户历史与发送偏好
- entrant response: 先对照实际维护报告，再判断新增工具价值

Claims: C19, C20 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

### 获客机制

- name: 高意图搜索
- entry: 代理商监控、客户报告相关搜索
- incumbent advantage: 现有厂商已有专门人群页面
- constraint: 未采集搜索量、排名与点击成本
- next move: 只继续研究具体任务词；缺 CPC 依据时不估通用投放预算

Claims: C8, C13 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S12](<https://betterstack.com/customers/clearmyinbox/>)

- name: 公开页 / 集成
- entry: 页面来源标识与特定任务适配器
- incumbent advantage: 已安装工具持续向同行展示
- constraint: 可见性未量化转化；集成依赖稳定接口
- next move: 先检查连接器和导出格式，不把生态用户当作可触达客户

Claims: C13, C14 [S12](<https://betterstack.com/customers/clearmyinbox/>) [S8](<https://uptimerobot.com/agency/>) [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

- name: 现有代理商关系
- entry: 已有客户网站代管业务的伙伴
- incumbent advantage: 服务商已有客户信任
- constraint: 本团队未提供伙伴或合格客户清单
- next move: 该路径保留条件性；所需触达是门槛，不是销售管道预测

Claims: C8, C13, C16 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S12](<https://betterstack.com/customers/clearmyinbox/>) [S1](<https://uptimerobot.com/pricing/>) [S4](<https://github.com/louislam/uptime-kuma>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

### 反证与结论翻转

- thesis: “竞争多，所以整个市场不值得做”
- support: 免费与组合替代压缩通用功能议价
- counterevidence: 厂商案例提到发现故障后开始采用，损失金额未核实。
- resolution: 否定本团队通用复制方案，不否定所有进入者
- reversal: 若具备明确自有渠道或未满足高价值任务，则重评

Claims: C2, C9, C16 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S12](<https://betterstack.com/customers/clearmyinbox/>) [S6](<https://ohdear.app/for/web-agencies>) [S8](<https://uptimerobot.com/agency/>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

- thesis: 代理商需要独立汇报工具吗？
- support: 一位评论者提及向客户汇报可用率，另一提问涉及两组站点。
- counterevidence: MainWP 与 WP Client Reports 已列出集成，统一平台也可能免去合并。
- resolution: 同一客户跨平台对账仍未验证。
- reversal: 需证实长期手工处理、原生导出不足和独立预算。

Claims: C14, C19, C20 [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

- thesis: “功能少，所以运营成本低”
- support: 复用已有监控可减少检测网络开发
- counterevidence: 认证、数据过期、误报与支持仍持续耗时
- resolution: 从只读和有限连接器开始；无交付证据不许诺可靠性
- reversal: 按范围重算成本；可行价格超出客户收益或容量时停止

Claims: C11, C14, C15 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S3](<https://www.openstatus.dev/pricing>)

### 条件执行路径

- stage: 明确具体任务
- deliverable: 核查 MainWP 和 WP Client Reports 能否为同一客户合并两个平台的同月数据。重点看缺失时段如何标注、还需多少人工复核。
- effort: 2–3 人天，估计
- dependency: 当前公开文档与带版本示例；不假定可访问
- gate: 任一工具已满足需求就停止。否则，先证实每月额外工时和单独采购预算，再考虑开发。

Claims: C8, C14, C19, C20 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

- stage: 限定只读最小范围
- deliverable: 两个获授权连接器 → 租户映射 → 过期标记 → 可审阅报告导出
- effort: 8–12 人天，估计
- dependency: 稳定文档接口、凭据隔离；此范围不含自建探针、短信、SSO
- gate: 不得串租户，来源与时间可追溯；凭据或接口不可靠则停止或缩小

Claims: C11, C14, C15 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S3](<https://www.openstatus.dev/pricing>)

- stage: 应用商业门槛
- deliverable: 替换支持成本假设；明确首批客户入口和可接受价格
- effort: 成本整理 2–3 人天，估计
- dependency: 尚无付费或留存验证；工时不包含销售周期
- gate: 贡献、服务容量与客户收益匹配前不扩大开发；证据可来自公开资料或可选试点

Claims: C7, C11, C12, C14 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

### 经济门槛：假设测算，非预测

\{"currency": "USD", "paying\_unit": "一个付费组织", "monthly\_prices": \[9, 29, 79\], "base\_price": 29, "monthly\_fixed\_cost": 6000, "variable\_cost\_per\_account": 4, "payment\_fee\_rate": 0.03, "hourly\_support\_cost": 30, "support\_minutes": \[10, 30, 60\], "base\_support\_minutes": 10, "monthly\_support\_hours": 40, "onboarding\_hours": 2, "payback\_months": 6, "acquisition\_rates": \[0.01, 0.03, 0.05\]\}

- 本节数字均为分析者选取的规划输入；价格梯度不代表已证明付费意愿。
- 每月 6,000 美元固定预算包含非客服研发与固定运营；排除另行计算的每账户支持人工，避免重复计费。
- 每账户月变动服务成本 4 美元、支付费率 3% 为占位假设，不是供应商报价；支持与上手人工按 30 美元/小时计。
- 每月支持容量 40 小时；新客户上手 2 小时。六个月获客预算假定六个月全部留存且正常回款。
- 这是贡献口径的运营门槛，不是净利润、收入预测或市场规模；未计税、退款、坏账、流失、扩展和阶梯式基础设施增长。
- 支持容量未扣除新客上手时间；同时获客会进一步压低实际容量，固定研发预算还需要具体架构估算。
- 1%、3%、5% 触达到付费率仅用于敏感性测算，不是已测转化；真实可触达客户与 CAC 未知。

| Monthly price | Support min/account/month | Contribution | Break-even accounts | Support capacity | Within capacity |
| --- | --- | --- | --- | --- | --- |
| 9 | 10 | -0.27 | not attainable | 240 | False |
| 9 | 30 | -10.27 | not attainable | 80 | False |
| 9 | 60 | -25.27 | not attainable | 40 | False |
| 29 | 10 | 19.13 | 314 | 240 | False |
| 29 | 30 | 9.13 | 658 | 80 | False |
| 29 | 60 | -5.87 | not attainable | 40 | False |
| 79 | 10 | 67.63 | 89 | 240 | True |
| 79 | 30 | 57.63 | 105 | 80 | False |
| 79 | 60 | 42.63 | 141 | 40 | False |

\{'contribution': 19.13, 'breakeven\_accounts': 314, 'capacity\_accounts': 240, 'feasible': False, 'acquisition\_budget': 54.78, 'minimum\_price\_at\_capacity': 35.05154639175258, 'required\_contacts': \[(0.01, 31400), (0.03, 10467), (0.05, 6280)\]\}

样本偏向英语厂商和 WordPress 工具。四个厂商案例中有一个关联案例。买方数量、获客成本和支持工时均未核实。

## 市场边界：五种任务，五种购买逻辑

先定义客户任务，再统计竞品。监控探针、事件平台与客户报告的价值不同。

任务 / 层次: 可用性检测 · 付费价值: 在用户投诉前发现外部故障。 · 现有供给 / 进入含义: UptimeRobot、Uptime Kuma：免费与自托管构成通用产品的竞争基线。 [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S20](<https://ohdear.app/case-studies/there-there>) [S4](<https://github.com/louislam/uptime-kuma>)

任务 / 层次: 功能 / 交易流程检测 · 付费价值: HTTP 成功并不等于核心业务流程可用。 · 现有供给 / 进入含义: Checkly 已提供代码与浏览器流程；垂直方案必须明确额外覆盖的任务。 [S15](<https://www.checklyhq.com/pricing/>)

任务 / 层次: 响应协同 · 付费价值: 将故障交给正确负责人，并保留处理记录。 · 现有供给 / 进入含义: Better Stack：替换告警规则与责任分工会增加迁移成本。 [S2](<https://betterstack.com/pricing>) [S12](<https://betterstack.com/customers/clearmyinbox/>)

任务 / 层次: 客户沟通 · 付费价值: 向订阅者与客户解释服务状态。 · 现有供给 / 进入含义: Statuspage、Instatus：沟通预算不能直接换算成探针数量。 [S9](<https://instatus.com/pricing>) [S10](<https://www.atlassian.com/software/statuspage/pricing>)

任务 / 层次: 多客户交付汇报 · 付费价值: 减少重复汇报，让托管服务的工作可见。 · 现有供给 / 进入含义: Oh Dear 已有客户报告，“面向代理商”本身不足以形成优势。 [S7](<https://ohdear.app/features/client-reporting>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

创业团队可以只服务一个任务；真正的竞争对象是客户当前的完整流程，包括人工衔接。

功能多不必然更好。简洁仍可能有价值，但节约的时间必须超过迁移与新增订阅的负担。

不投入无差别的全栈复制品；更窄的任务应分别对比最接近的竞品与替代办法。

## 公开记录能说明什么

服务报价、评论和技术请求各自指向不同任务，均不能确定附加产品的付费市场。

公开案例: ClearMyInbox / Better Stack · 机制 / 推断: 未察觉的故障产生紧迫性，外部检测进入日常运营。 · 边界: 供应商选取的案例，缺少真实付费记录与对照组。 [S12](<https://betterstack.com/customers/clearmyinbox/>)

公开案例: TrueLayer / Checkly · 机制 / 推断: 自动配置与告警归属的价值超出“检测在线”。 · 边界: 企业级流程；不能把案例中 60% 的工时节省套用给两人客户。 [S16](<https://www.checklyhq.com/case-study/truelayer/>)

公开案例: Consensys / Checkly · 机制 / 推断: 整合工具可能胜过多供应商拼接流程。 · 边界: 账单降幅据称为 40%；同时反驳“再增加一个聚合层就有价值”。 [S17](<https://www.checklyhq.com/case-study/consensys/>)

公开案例: There There / Oh Dear · 机制 / 推断: 内部健康与外部可达性不同。 · 边界: 存在创始人关联：可解释技术问题，不能作为独立购买验证。 [S20](<https://ohdear.app/case-studies/there-there>)

公开案例: Uptime Kuma \#128 / \#84 · 机制 / 推断: 分别请求权限限制和异地检测。 · 边界: 同一项目两条 2021 年请求。表态和克隆量不能验证代理商需求。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

公开案例: MainWP 社区 · 机制 / 推断: 2022 年一则提问将十个网站分给两家服务。 · 边界: 两组站点。未证明同一客户需要合并报告或现版本仍有限制。 [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

公开案例: WP Client Reports · 机制 / 推断: 一名评论者提到将可用率与维护工作一同汇报。 · 边界: 一则 2020 年评论，无法测算普遍性、付费或工时。 [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

公开案例: Inspry 维护服务 · 机制 / 推断: 每月 $199 套餐含站点维护、监控和工作报告。 · 边界: 服务包标价，不能当成软件预算。 [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

需求分为故障发现、自动化与协同。付费切换必须改善其中一处成本或风险。

四个厂商故事包含两则 Checkly 案例和一个关联案例。评论者独立性未核实。

可核实公开供给和个别叙述。普遍性、未满足任务和付费仍未知。

## Oh Dear 故障样本的三个统计口径

2026 年 1–11 月 · 访问于 2026-12-20 · 仅限 Oh Dear 监测的站点。不能据此推算全网或收入。

信号: 事件 · 恢复时长中位数 1.9 分钟 · 解读: 每分钟 HTTP 检查，异地确认，从首次失败计至首次成功。 · 产品含义: 排除不足一分钟的故障。恢复时长无法反映人工工时。 [S19](<https://ohdear.app/uptime-statistics>)

信号: 站点 · 67.3% · 解读: 受监测站点中至少一次故障的站点占比，每个受影响站点计一次。 · 产品含义: 一站可有多次故障，站点数不能代替付费组织数。 [S19](<https://ohdear.app/uptime-statistics>)

信号: 时长 · 平均可用率 98.74% · 解读: 站点在线时长除以观测时长。样本平均值由厂商报告。 · 产品含义: 不能与故障次数占比合并，或反推精确站点数。 [S19](<https://ohdear.app/uptime-statistics>)

按恢复时长统计的故障次数占比 — Oh Dear · 2026 标签 · 2026 年 1–11 月 · 共 2,877,729 次故障。访问于 2026-12-20，按故障次数计算占比并舍入。

1 小时内: 98.8 % [S19](<https://ohdear.app/uptime-statistics>)

1—6 小时: 0.8 % [S19](<https://ohdear.app/uptime-statistics>)

超过 6 小时: 0.4 % [S19](<https://ohdear.app/uptime-statistics>)

监控发现症状；避免损失还取决于检测是否相关、告警是否送达、是否及时响应。

确切站点数、各站点观测时长及权重未知。短时故障也可能损失很大，时长不能给影响定价。

围绕明确且可靠的结果定义产品与责任，避免无依据地宣称节约金额或避免停机。

## 买方价值与可比工作负载

比较完成任务的成本，不能只对比套餐标价。下列为演算场景，并非供应商报价或实测收益。

场景 / 假设: 假设 20 个客户，工时价值 30 美元/小时，工具 79 美元/月 · 计算: 每客户省 15 分钟，月价值 150 美元，余 71 美元。省 5 分钟则仅值 50 美元，差 29 美元。 · 决策含义: 未计接入和复核，每客户每月需节省 7.9 分钟才抵标价。实际节省和付费意愿未知。

场景 / 假设: 功能检测：10 条流程，每 5 分钟一次，按 30 天计 · 计算: 10 × 12 × 24 × 30 = 86,400 次；3 地并行则为 259,200 次 · 决策含义: 运行次数、监控数量、站点套餐不能互换；执行时长与重试可能增加用量。 [S15](<https://www.checklyhq.com/pricing/>)

场景 / 假设: 可用性：一个端点，每 5 分钟与每 1 分钟 · 计算: 30 天分别为 8,640 与 43,200 次计划执行，未计重试 · 决策含义: 执行量五倍不代表价值五倍，还取决于故障时长与响应延迟。 [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

可行价格必须同时满足增量买方价值与供方服务成本。USD 29/79 梯度只检验供方经济性，此处补足买方约束。

节省的时间可能用于其他任务，而非减少工资支出；不能将同一项工时同时计算为现金节省与新增收入。

选择套餐前明确端点/流程、地区、间隔、时长、席位、留存、订阅者和超额费用；完整配置未经核实，不填写确定总价。

## 进入方案：比较生意，而非只比较功能

以下为“两名创始人、无自有渠道”假设下的定性判断，不编造机会评分。

方案: 通用低价监控 · 可能赢的理由: 上手简单，受众宽 · 最强反证: 已有可商用免费 SaaS 与开源替代 · 判断: 不投入功能平齐的复制品 [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S4](<https://github.com/louislam/uptime-kuma>)

方案: 代理商品牌套件 · 可能赢的理由: 重复的客户汇报与权限管理 · 最强反证: Oh Dear 与 UptimeRobot 已覆盖该人群 · 判断: 不能以人群定位本身作为差异 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

方案: AI 配置助手 · 可能赢的理由: 减少配置工时 · 最强反证: 现有厂商已提供智能体配置流程 · 判断: 视为功能，不是已证明的壁垒 [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

方案: 双平台月报 · 可能赢的理由: 为同一客户保留两套监控 · 最强反证: MainWP 或 WP Client Reports 或已足够，统一工具可免去合并。 · 判断: 待验证。核实导出能力、耗时和预算前不开发。 [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

方案: 先提供配置 / 迁移服务 · 可能赢的理由: 先为有限任务收费，再考虑持续软件 · 最强反证: 人工服务不易扩张，目前没有已验证客户或付费 · 判断: 有行业触达资源时才有意义，当前证据不足 [S16](<https://www.checklyhq.com/case-study/truelayer/>)

开发最便宜不等于经营最便宜。附加层省去探针网络，但承担接口与支持；服务业务则改变了商业模式。

已有代理商客户、专属流程或经过验证的渠道，可能改变选择；本报告尚无这些优势的证据。

当前选择：停止通用产品开发；混合工具方案仅保留为范围小、可撤回的研究选项。

## 市场潜力：从网站数量到付费组织

分母应是存在未满足任务且能够触达购买流程的组织；网站、星标和故障次数不是同一单位。 等宽节点表示筛选逻辑，不代表已知客户数量。

筛选层: 类别总体 · 必须确认什么: 特定地区运营相关服务的组织数 · 当前认识 / 影响: 未知；不能将全网网站数乘以月费

筛选层: 可服务任务 · 必须确认什么: 同一客户必须保留两套工具并合并报告 · 当前认识 / 影响: 未知。排除原生报告、现有插件或单平台即可解决的情形。 [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

筛选层: 可触达买方 · 必须确认什么: 明确渠道、采购权限和可重复获客工时 · 当前认识 / 影响: 无合格客户名单；所需触达量不等于现成线索

筛选层: 经营最低规模 · 必须确认什么: 足够留存客户，且不超过支持与获客容量 · 当前认识 / 影响: 假设 USD 29 方案需 314 客户但只能支持 240；USD 79、每客户支持 10 分钟时需 89 客户

全球市场大也可能无法进入；小而可触达的细分可能养活两名创始人。合格分母缺失时，经营门槛比 TAM 大数字更可信。

不估计市场增长率或收入份额。案例解释机制，不能量化普遍程度或此产品的愿付价。

替代方案的规模判断仍不充分，成本情景有利不能单独升级为“值得开发”。

## 会改变产品范围的运营风险

以下为结合类别特征的工程与商业判断，不代表已测得的事故概率。

失效方式: 上游数据过期或缺失 · 后果: 绿色报告可能错误暗示一切正常 · 范围 / 验收边界: 显示来源时间与未知状态，缺失数据不能转换为正常

失效方式: 误报 / 相关性故障 · 后果: 增加支持成本并损害信任；一个探针失败不等于客户受损 · 范围 / 验收边界: 初期只读，保留上游事件上下文与责任归属 [S13](<https://status.betterstack.com/incident/1097882>) [S19](<https://ohdear.app/uptime-statistics>)

失效方式: 租户与凭证混淆 · 后果: 报告发错客户或跨租户泄露 · 范围 / 验收边界: 每租户独立凭证、映射审核、导出隔离、撤销测试

失效方式: 连接器 / API 变更 · 后果: 维护量随接口版本增加，不仅随客户数增加 · 范围 / 验收边界: 限制连接器数量，保存版本样本并检查限流

失效方式: 上手占用支持容量 · 后果: 可能尚未达到稳态盈亏点就耗尽工时 · 范围 / 验收边界: 40 小时减去 10 × 2 小时，余 20 小时。每户 10 分钟，期末容量共 120 户，含 10 户新增和 110 户留存。

原先的 240 客户容量是稳态上限，未计上手，不能直接用于增长月份；接口支持也使固定单客户成本偏乐观。

更好自动化或更窄接口范围可减少工时，更复杂上手可增加工时，目前都未实测。

若后续证据支持原型，先做历史、只读报告；可靠性与租户隔离明确前，不承诺告警、SLA 或自动发给客户。

## 增长、预算与交付约束：情景压力测试

在同样月增 10 户、月流失 3% 的假设下，当前方案与仅提价方案都会在 M15 首次超过交付容量。提价方案在 M15 出现单月非负，但同月也超出可执行范围。若将新客上手降到 0.5 小时，M14 可首次单月非负且期内不超容量，但到 M24 仍未收回累计投入。

- 所有情景输入都是分析者选择的压力测试假设，并非实测获客、留存或支付意愿。29 与 79 美元都假设月增 10 户，仅用于控制变量比较，不意味着涨价不会影响需求。
- 从零客户起步；每月先对期初账户计算流失，再加入新客。按期末账户计一个完整月收入和支持工作，不处理按日折算、扩张收入或退款。
- 固定预算、费率、服务成本、支持分钟和人工时薪沿用统一经济模型。新客上手与存量支持共享每月 40 小时；获客人工须纳入每新客 150 美元的假设获客投入。
- M0 扣除假设的 8,000 美元开发启动预算。余额包含人工机会成本，属于模型资源预算，并非经审计现金流；未计税、账期、融资、阶梯招聘或基础设施扩容。
- 不暗中增加容量，也不把需求自动裁掉。首次超容量之后用虚线标记不可执行的未约束延伸，其账面盈利不能当成现有资源下可实现的结果。
- 单月收支平衡不等于收回累计投入；情景是敏感性示例，不是概率预测或统计置信区间。

### 当前价格与流程

| 假设输入 | 取值 |
| --- | --- |
| 每月新增账户 | 10 |
| 月流失率 | 3.0% |
| 每账户月费 | USD 29.00 |
| 每新账户接入工时 | 2 |
| 每新账户获客投入 | USD 150.00 |

| 模型输出 | 结果 |
| --- | --- |
| 每账户月贡献 | USD 19.13 |
| 首次超过交付容量 | M15 |
| 超限前首次月度收支非负 | 期内未达到 |
| 容量内首次累计回本 | 期内未达到 |
| 首次超限时缺少工时 | 0.37 h |
| 不限制容量的首次累计回本 | 期内未达到 |
| 不限制容量的最大累计缺口 | USD 156,280.82 |
| 不限制容量的期末累计余额 | USD -156,280.82 |

超限后的行仅为不限制容量的外推；含劳动估值，不是现金流预测。

| 月份 | 活跃账户 | 接入与支持工时 | 月度余额 / USD | 累计余额 / USD | 超过容量 |
| --- | --- | --- | --- | --- | --- |
| 1 | 10.00 | 21.67 | -7,908.70 | -15,908.70 | 否 |
| 2 | 19.70 | 23.28 | -7,723.14 | -23,631.84 | 否 |
| 3 | 29.11 | 24.85 | -7,543.14 | -31,174.98 | 否 |
| 4 | 38.24 | 26.37 | -7,368.55 | -38,543.53 | 否 |
| 5 | 47.09 | 27.85 | -7,199.19 | -45,742.73 | 否 |
| 6 | 55.68 | 29.28 | -7,034.92 | -52,777.65 | 否 |
| 7 | 64.01 | 30.67 | -6,875.57 | -59,653.22 | 否 |
| 8 | 72.09 | 32.01 | -6,721.00 | -66,374.22 | 否 |
| 9 | 79.92 | 33.32 | -6,571.07 | -72,945.29 | 否 |
| 10 | 87.53 | 34.59 | -6,425.64 | -79,370.94 | 否 |
| 11 | 94.90 | 35.82 | -6,284.57 | -85,655.51 | 否 |
| 12 | 102.05 | 37.01 | -6,147.73 | -91,803.24 | 否 |
| 13 | 108.99 | 38.17 | -6,015.00 | -97,818.24 | 否 |
| 14 | 115.72 | 39.29 | -5,886.25 | -103,704.50 | 否 |
| 15 | 122.25 | 40.37 | -5,761.37 | -109,465.86 | 是 |
| 16 | 128.58 | 41.43 | -5,640.22 | -115,106.09 | 是 |
| 17 | 134.72 | 42.45 | -5,522.72 | -120,628.80 | 是 |
| 18 | 140.68 | 43.45 | -5,408.74 | -126,037.54 | 是 |
| 19 | 146.46 | 44.41 | -5,298.17 | -131,335.71 | 是 |
| 20 | 152.07 | 45.34 | -5,190.93 | -136,526.64 | 是 |
| 21 | 157.51 | 46.25 | -5,086.90 | -141,613.54 | 是 |
| 22 | 162.78 | 47.13 | -4,985.99 | -146,599.54 | 是 |
| 23 | 167.90 | 47.98 | -4,888.11 | -151,487.65 | 是 |
| 24 | 172.86 | 48.81 | -4,793.17 | -156,280.82 | 是 |

### 只提高客单价

| 假设输入 | 取值 |
| --- | --- |
| 每月新增账户 | 10 |
| 月流失率 | 3.0% |
| 每账户月费 | USD 79.00 |
| 每新账户接入工时 | 2 |
| 每新账户获客投入 | USD 150.00 |

| 模型输出 | 结果 |
| --- | --- |
| 每账户月贡献 | USD 67.63 |
| 首次超过交付容量 | M15 |
| 超限前首次月度收支非负 | 期内未达到 |
| 容量内首次累计回本 | 期内未达到 |
| 首次超限时缺少工时 | 0.37 h |
| 不限制容量的首次累计回本 | 期内未达到 |
| 不限制容量的最大累计缺口 | USD 58,841.36 |
| 不限制容量的期末累计余额 | USD -39,355.56 |

超限后的行仅为不限制容量的外推；含劳动估值，不是现金流预测。

| 月份 | 活跃账户 | 接入与支持工时 | 月度余额 / USD | 累计余额 / USD | 超过容量 |
| --- | --- | --- | --- | --- | --- |
| 1 | 10.00 | 21.67 | -7,423.70 | -15,423.70 | 否 |
| 2 | 19.70 | 23.28 | -6,767.69 | -22,191.39 | 否 |
| 3 | 29.11 | 24.85 | -6,131.36 | -28,322.75 | 否 |
| 4 | 38.24 | 26.37 | -5,514.12 | -33,836.86 | 否 |
| 5 | 47.09 | 27.85 | -4,915.39 | -38,752.26 | 否 |
| 6 | 55.68 | 29.28 | -4,334.63 | -43,086.89 | 否 |
| 7 | 64.01 | 30.67 | -3,771.29 | -46,858.18 | 否 |
| 8 | 72.09 | 32.01 | -3,224.85 | -50,083.04 | 否 |
| 9 | 79.92 | 33.32 | -2,694.81 | -52,777.85 | 否 |
| 10 | 87.53 | 34.59 | -2,180.66 | -54,958.51 | 否 |
| 11 | 94.90 | 35.82 | -1,681.94 | -56,640.46 | 否 |
| 12 | 102.05 | 37.01 | -1,198.19 | -57,838.64 | 否 |
| 13 | 108.99 | 38.17 | -728.94 | -58,567.58 | 否 |
| 14 | 115.72 | 39.29 | -273.77 | -58,841.36 | 否 |
| 15 | 122.25 | 40.37 | 167.74 | -58,673.62 | 是 |
| 16 | 128.58 | 41.43 | 596.01 | -58,077.61 | 是 |
| 17 | 134.72 | 42.45 | 1,011.43 | -57,066.18 | 是 |
| 18 | 140.68 | 43.45 | 1,414.39 | -55,651.79 | 是 |
| 19 | 146.46 | 44.41 | 1,805.25 | -53,846.54 | 是 |
| 20 | 152.07 | 45.34 | 2,184.40 | -51,662.14 | 是 |
| 21 | 157.51 | 46.25 | 2,552.16 | -49,109.98 | 是 |
| 22 | 162.78 | 47.13 | 2,908.90 | -46,201.08 | 是 |
| 23 | 167.90 | 47.98 | 3,254.93 | -42,946.15 | 是 |
| 24 | 172.86 | 48.81 | 3,590.58 | -39,355.56 | 是 |

### 高价与简化上手

| 假设输入 | 取值 |
| --- | --- |
| 每月新增账户 | 10 |
| 月流失率 | 3.0% |
| 每账户月费 | USD 79.00 |
| 每新账户接入工时 | 0.5 |
| 每新账户获客投入 | USD 150.00 |

| 模型输出 | 结果 |
| --- | --- |
| 每账户月贡献 | USD 67.63 |
| 首次超过交付容量 | 期内未达到 |
| 超限前首次月度收支非负 | M14 |
| 容量内首次累计回本 | 期内未达到 |
| 首次超限时缺少工时 | — |
| 不限制容量的首次累计回本 | 期内未达到 |
| 不限制容量的最大累计缺口 | USD 52,717.58 |
| 不限制容量的期末累计余额 | USD -28,555.56 |

超限后的行仅为不限制容量的外推；含劳动估值，不是现金流预测。

| 月份 | 活跃账户 | 接入与支持工时 | 月度余额 / USD | 累计余额 / USD | 超过容量 |
| --- | --- | --- | --- | --- | --- |
| 1 | 10.00 | 6.67 | -6,973.70 | -14,973.70 | 否 |
| 2 | 19.70 | 8.28 | -6,317.69 | -21,291.39 | 否 |
| 3 | 29.11 | 9.85 | -5,681.36 | -26,972.75 | 否 |
| 4 | 38.24 | 11.37 | -5,064.12 | -32,036.86 | 否 |
| 5 | 47.09 | 12.85 | -4,465.39 | -36,502.26 | 否 |
| 6 | 55.68 | 14.28 | -3,884.63 | -40,386.89 | 否 |
| 7 | 64.01 | 15.67 | -3,321.29 | -43,708.18 | 否 |
| 8 | 72.09 | 17.01 | -2,774.85 | -46,483.04 | 否 |
| 9 | 79.92 | 18.32 | -2,244.81 | -48,727.85 | 否 |
| 10 | 87.53 | 19.59 | -1,730.66 | -50,458.51 | 否 |
| 11 | 94.90 | 20.82 | -1,231.94 | -51,690.46 | 否 |
| 12 | 102.05 | 22.01 | -748.19 | -52,438.64 | 否 |
| 13 | 108.99 | 23.17 | -278.94 | -52,717.58 | 否 |
| 14 | 115.72 | 24.29 | 176.23 | -52,541.36 | 否 |
| 15 | 122.25 | 25.37 | 617.74 | -51,923.62 | 否 |
| 16 | 128.58 | 26.43 | 1,046.01 | -50,877.61 | 否 |
| 17 | 134.72 | 27.45 | 1,461.43 | -49,416.18 | 否 |
| 18 | 140.68 | 28.45 | 1,864.39 | -47,551.79 | 否 |
| 19 | 146.46 | 29.41 | 2,255.25 | -45,296.54 | 否 |
| 20 | 152.07 | 30.34 | 2,634.40 | -42,662.14 | 否 |
| 21 | 157.51 | 31.25 | 3,002.16 | -39,659.98 | 否 |
| 22 | 162.78 | 32.13 | 3,358.90 | -36,301.08 | 否 |
| 23 | 167.90 | 32.98 | 3,704.93 | -32,596.15 | 否 |
| 24 | 172.86 | 33.81 | 4,040.58 | -28,555.56 | 否 |

重新考虑投入，需要用可信证据替代获客与留存假设，说明更高价格仍有足够买方价值，并验证简化后的上手工时。缩小首期范围还应降低开发和固定运营预算；只提价不能解决交付问题。

## 验证实验

### 1. 可选公开资料复查，同一客户的汇报缺口

- 将两款 WordPress 工具带日期的公开导出样例与同一客户、两家平台、同一月份的要求对照，缺失信息单列。
- 来源标注、统一周期、缺失时段和复核工时。
- 通过阈值：仅在现有导出后仍观察到手工对账时继续研究，付费须另证。
- 失败动作：原生输出足够则停止。未披露的能力保留未知。
- 1 person-days (estimate)
- Claims: C14, C19, C20

## 反证与重新考虑条件

- 漏报可能触发采用监控。历史评论也提及向客户汇报可用率。两项任务均可能由现有工具完成。
- 已有代理商客户群或有价值集成的团队，获客成本和结论可能不同。
- 公开功能页可能夸大实际适配；列有某功能仍可能无法解决特定流程。
- 仅当独立记录证实同一客户反复对账、现有方案不足、净节省可量化且有单独预算时再评估。原生导出足够，则停止。
- 用有范围依据的支持/托管估算和具体合格客户入口替换假设，重算服务能力与获客预算。

## 未知项与采样限制

- 样本偏英语厂商与 WordPress 工具。四个厂商案例含一个关联案例，三个讨论串中两个来自同一项目。
- 克隆量、星标、表态和功能请求均无法识别购买组织。仅一条自选评论。未联系他人、试用、结算或查验交易。
- Oh Dear 的 2026 标签覆盖 1–11 月。站点数、加权方法和原始日志不足以独立重算，不能外推全网或小团队。
- 缺少该附加产品的预算、需求频率、转化、留存、获客成本和支持工时，市场规模未知。
- 公开条款可能改变，未保存完整网页或验证结算和实际集成。截图保留 11 月采集日期。

## 判断台账

\[C1\] supported / low — Uptime Kuma 一个讨论串提出朋友共管服务时限制编辑权限。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

请求与表态同源，作者未描述代理商购买决策。 不能从角色权限或表态推断报告需求与付费。

\[C2\] supported / medium — 样本中的免费托管档和自托管方案覆盖基础检测。 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

多家产品公开页面交叉显示替代路径；未测试体验、可靠性或市场份额。 先证明迁移理由和工作流差异。

\[C3\] supported / medium — 公开套餐按检测频率、配额和团队权限分档。 [S1](<https://uptimerobot.com/pricing/>) [S3](<https://www.openstatus.dev/pricing>) [S9](<https://instatus.com/pricing>)

多家公开定价支持商业供给结构；对新进入者潜力的判断是分析推断，不是收入事实。 不以现成套餐价格乘以任意行业人数；先判断自己能服务的具体细分。

\[C4\] hypothesis / low — 开发者社区与模板集成可能是首批触达渠道。

尚未测量渠道规模、获客成本或转化率。 访谈与小规模分发实验后才估计可触达账户。

\[C5\] hypothesis / low — 以低价作为唯一差异可能不足以驱动迁移；自托管用户也可能优先选择自行维护。 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>)

由免费及自托管替代推导的风险，未通过买家访谈证实。 实验必须询问切换成本、数据控制与预算。

\[C6\] supported / medium — 定价页文字不足以确认哪些 SSL 检测免费。 [S1](<https://uptimerobot.com/pricing/>)

直接读取同一页面发现冲突；保留未知而未自行裁定。 比较关键功能前核实当前套餐。

\[C7\] unknown / low — 未获得合资格付费账户、转化和留存基数，无法可靠计算本细分的 TAM/SAM/SOM。

本次采样未取得足够的规模输入。 规模金额保留未知，不妨碍基于竞争格局给出当前方向建议。

\[C8\] supported / medium — Oh Dear 提供分站点授权与带署名月报。UptimeRobot 列出白标状态页。 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

两家官方说明涉及不同交付物。 分别核实交付物和品牌要求。

\[C9\] supported / low — 一个厂商案例将漏报的 API 故障与采用监控联系起来。 [S12](<https://betterstack.com/customers/clearmyinbox/>)

厂商选例无法识别典型行为或因果效应。 延迟发现是可能诱因，预算仍未知。

\[C10\] supported / low — 两条 Uptime Kuma 请求分别涉及角色与多地探针接入同一系统。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

均为同一项目 2021 年的请求。 区分探针地点、厂商数量和客户汇报。

\[C11\] hypothesis / low — 告警质量与权限变更可能持续消耗工程时间。 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

一次事故和一个项目依赖不能提供工时分布。 分别估算告警与报告成本。

\[C12\] supported / medium — 定价单位包括网站、响应者许可和受众配额；只比每监控单价会遗漏客户真实账单。 [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

计费单位可识别，等价配置总价未知。 按固定工作量核价后再比较成本。

\[C13\] supported / low — 一位创始人提及同行状态页。两家厂商设有代理商方案。 [S12](<https://betterstack.com/customers/clearmyinbox/>) [S8](<https://uptimerobot.com/agency/>) [S6](<https://ohdear.app/for/web-agencies>)

一次发现路径缺少转化分母。 获客成本和合格触达量保留未知。

\[C14\] hypothesis / low — 若同一客户必须保留两个监控平台，代理商可能看重统一口径的月报。 [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

历史问题涉及两组站点，现有工具列出集成，统一工具也可能消除任务。 对照原生导出核查同一账期、缺失数据和客户隔离。

\[C15\] hypothesis / low — 上游新功能或套装供应商可能抹平薄层附加功能优势；不宜仅靠权限功能立项。 [S7](<https://ohdear.app/features/client-reporting>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S3](<https://www.openstatus.dev/pricing>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

相邻产品已捆绑部分功能，未来路线和时间未知。 检查一次原生导出是否会消除优势。

\[C16\] hypothesis / low — 对于缺少渠道优势的两人团队，公开证据更支持停止通用复制品，只进一步审查边界明确的集成机会。 [S1](<https://uptimerobot.com/pricing/>) [S4](<https://github.com/louislam/uptime-kuma>) [S6](<https://ohdear.app/for/web-agencies>) [S8](<https://uptimerobot.com/agency/>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

已有供给提高切换门槛，团队产能和渠道条件仍是假设。 明确买方、增量价值和可行渠道后再评估。

\[C17\] supported / medium — Instatus Starter 列出 5 名团队成员与 2 名值班人员。 [S9](<https://instatus.com/pricing>)

同一套餐对照表列出两项配额。 按实际值班人数核价。

\[C18\] supported / medium — 自动化与整合是公开案例中的采用理由，但不证明新的汇报附加层具有需求。 [S15](<https://www.checklyhq.com/pricing/>) [S16](<https://www.checklyhq.com/case-study/truelayer/>) [S17](<https://www.checklyhq.com/case-study/consensys/>)

供应商发布的案例，结果未经独立核实。 对比真实流程及工具整合替代方案。

\[C19\] supported / medium — MainWP 与 WP Client Reports 均列出外部监控集成和品牌客户报告。 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

两份产品说明可核对宣称覆盖范围。 须核实同时汇总能力，才能判定空白。

\[C20\] unknown / low — 同一客户双平台报告的频率、可节省工时和独立付费意愿均未知。 [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

提问、评论和服务包涉及不同任务。没有独立购买记录。 不能推断已验证的付费需求或可获市场。

\[C21\] supported / medium — Oh Dear 报告的 2026 年 1–11 月受监测样本故障时长中位数为 1.9 分钟。 [S19](<https://ohdear.app/uptime-statistics>)

单一厂商数据，故障时长、受影响站点与在线时间分母不同。 不推算全网站点、避免损失或收入。

## 证据台账

\[E1\] fact / competition / 2026-12-20 — 免费档列出 50 个监控、每 5 分钟检测，允许个人及商业使用。Solo 为 60 秒。 [S1](<https://uptimerobot.com/pricing/>)

页面配额，未实测性能和资格。

\[E2\] fact / competition / 2026-12-20 — 个人项目免费档列出 10 个监控/心跳和 1 个状态页。 [S2](<https://betterstack.com/pricing>)

免费资格按厂商表述；不是使用或付费规模证据。

\[E3\] fact / competition / 2026-12-20 — Starter 标价 USD 30/月；年付 USD 300/年，折合 25/月。 [S3](<https://www.openstatus.dev/pricing>)

两种计费方式分开记录；税费和额外功能费用未在结账页验证。

\[E4\] fact / competition / 2026-12-20 — 项目提供可自行部署的监控工具与 Docker 部署说明。 [S4](<https://github.com/louislam/uptime-kuma>)

自托管仍需承担服务器、升级、备份与维护成本，未量化。

\[E5\] fact / demand / 2021-07-30 — 2021-07-30 一位与朋友共管服务的用户提出角色权限请求，希望朋友能新增监控，不能改删他人监控或修改通知。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

仅一条权限请求。无法验证代理商白标报告需求、普遍性或购买意愿。

\[E6\] fact / risks / 2026-12-20 — 免费档列表出现 SSL 和域名到期条目，对比文字提示 SSL 监控需要付费。 [S1](<https://uptimerobot.com/pricing/>)

图标或检查类型差异可能造成歧义，免费资格未确认。

\[E7\] fact / competition / 2026-12-20 — 访问时套餐对比表列出 Solo 起价 USD 108/年；页面基础 Solo 档含 10 个监控。 [S1](<https://uptimerobot.com/pricing/>)

年付折算为 USD 9/月；与其他产品的配额不同，税费与结账总价未核实。

\[E8\] fact / competition / 2026-12-20 — 访问时官方定价 FAQ 列出免费 Hobby 档：1 个监控、1 个状态页，最短 10 分钟检查间隔。 [S3](<https://www.openstatus.dev/pricing>)

公开套餐描述，不代表登录实测；与付费 Starter 的配额和功能不同。

\[E9\] fact / competition / 2026-12-20 — Oh Dear 列出按站点授权访客、标签分组和分站点路由。 [S6](<https://ohdear.app/for/web-agencies>)

未实测客户隔离或使用情况。

\[E10\] fact / competition / 2026-12-20 — 按监控项启用上月月报，最多 5 位收件人。可加标志和品牌色，仍有厂商署名。 [S7](<https://ohdear.app/features/client-reporting>)

可定制品牌，完整白标、实际送达与跨平台合并均未验证。

\[E11\] fact / competition / 2026-12-20 — UptimeRobot 的 Team 最多 100 个白标状态页，Scale 不限数量。 [S8](<https://uptimerobot.com/agency/>)

状态页不能证明具备客户月报流程。

\[E12\] fact / competition / 2026-12-20 — Instatus 免费档列出 15 个监控、5 名团队成员、2 名值班人员。Pro 每团队按月 20 美元，年付月均 15 美元。 [S9](<https://instatus.com/pricing>)

核对页首及年付对照，未核实附加费用与结算。

\[E13\] fact / competition / 2026-12-20 — 公开页 Hobby 为 29 美元/月；免费档含 100 订阅者、25 组件；更高档提供受众和治理功能。 [S10](<https://www.atlassian.com/software/statuspage/pricing>)

公开描述；未验证体验质量、采用规模或实际经济价值。

\[E14\] fact / demand / 2021-07-19 — \#84 请求多地远程执行检测，汇入同一个 Uptime Kuma 实例。 [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

与 \#128 同一项目。多地检测不能推出多厂商汇总或代理商购买行为。

\[E15\] fact / demand / 案例日期未知 — Better Stack 案例中，一位独立创始人称从账单发现 API 故障已持续约两周，参考同行状态页后添加了三个监控和一个状态页。 [S12](<https://betterstack.com/customers/clearmyinbox/>)

厂商选例。损失、付款与采用率均未验证。

\[E16\] fact / risks / 2026-10-21 — 服务商披露网络事故引发单区域误报，并建议使用多区域监控。 [S13](<https://status.betterstack.com/incident/1097882>)

一次事故说明一种运行风险，不能代表该厂商整体误报率。

\[E17\] fact / risks / 2026-01-11 至 13 日更新，2026-12-20 状态与表态 — \#128 显示 Open，首帖有 348 个赞、37 个火箭。1 月 11 日时间线标为受 BetterAuth \#6200 阻塞，1 月 13 日置顶说明关联 \#6200、\#6276 并提到评审工作量。 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

与 E5 同帖，表态可重叠、可变，不能相加计客户。未确认交付日期或实测功能。

\[E18\] fact / risks / 2026-12-20 — 代理商 FAQ 区分为客户提供监控与通过合作模式转售监控平台。 [S8](<https://uptimerobot.com/agency/>)

产品定位说明，不是法律意见或已确认的集成协议。

\[E19\] fact / competition / 2026-12-20 — Better Stack Responder 每许可月付 34 美元，年付月均 29 美元。 [S2](<https://betterstack.com/pricing>)

监控额度和附加项需另算。

\[E20\] fact / competition / 2026-12-20 — 付费套餐列出不限团队成员；高档提供私有检测点，另列去品牌选项费用。 [S3](<https://www.openstatus.dev/pricing>)

公开描述；未验证体验质量、采用规模或实际经济价值。

\[E21\] fact / competition / 2026-12-20 — 当前仓库文档列出多个状态页与域名映射。 [S4](<https://github.com/louislam/uptime-kuma>)

公开描述；未验证体验质量、采用规模或实际经济价值。

\[E22\] fact / competition / 2026-12-20 — Oh Dear 的 Freelance、Studio、Agency 分别列出 10、25、50 个站点或服务器，用户数不限。 [S14](<https://ohdear.app/pricing>)

仅使用配额，未确认完整报价。

\[E23\] fact / competition / 2026-12-20 — Checkly Starter 每月列出 25,000 次 API 和 3,000 次浏览器执行，支持 Playwright 和代码化检测。 [S15](<https://www.checklyhq.com/pricing/>)

运行类型和计费规则不同，未估算等价总价。

\[E24\] fact / demand / 案例统计期未核实 — TrueLayer 案例称，选择 Checkly 的原因包括 Terraform 自动化与按标签路由 PagerDuty；监控投入时间据称减少 60%。 [S16](<https://www.checklyhq.com/case-study/truelayer/>)

厂商自选案例，未独立核查账单及因果关系。

\[E25\] fact / demand / 案例统计期未核实 — Consensys 案例称，将合成监控整合到 Checkly，并保留自托管可观测系统；相关监控账单据称下降 40%。 [S17](<https://www.checklyhq.com/case-study/consensys/>)

厂商选取的企业案例，不能代表小团队。

\[E26\] fact / competition / 页面更新于 2026-07-29 — UptimeRobot 介绍经邮件确认的智能体配置。商业免费使用受公平使用规则约束，50 个监控，每 5 分钟一次。 [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

与 E1 同一厂商，未配置或注册。

\[E27\] fact / demand / 2026-01 – 2026-11 — Oh Dear 受监测样本共记录 2,877,729 次故障。其中 98.8% 在一小时内恢复，0.8% 历时 1–6 小时，0.4% 超过六小时。故障恢复时长中位数为 1.9 分钟。 [S19](<https://ohdear.app/uptime-statistics>)

2026-12-20 核对 2026 标签。每分钟 HTTP 检查，异地复核，从首次失败计至首次成功，排除不足一分钟的故障。占比经过舍入，无原始日志。

\[E28\] fact / demand / 案例统计期未核实 — There There 案例描述：内部健康检查正常，但服务器从外部不可达；页面披露了双方共同创始人的关联。 [S20](<https://ohdear.app/case-studies/there-there>)

文中 Spatie 创始人兼任 Oh Dear 联合创始人，存在关联，不能用于独立购买验证。

\[E29\] fact / competition / 2026-12-20 — MainWP 免费插件列出 Uptime Robot、Better Uptime、NodePing 或 Site24x7。Pro Reports 支持品牌报告，可列可用率、事件数和响应时间。 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>)

未确认同一客户报告可同时导入多个来源。

\[E30\] fact / demand / 2022-01-29 – 2022-01-30 — 一名 MainWP 用户询问两家服务各监控五个站点。回复称当时只能查看选中 API 的列表，两家仍可分别告警。 [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

历史单帖涉及两组站点，未证明同一客户合并报告、现行限制或预算。

\[E31\] fact / competition / 2026-12-20 — WP Client Reports 的 Pro 版列出品牌定制、每周或每月定时发送及 Uptime Robot 和 Pingdom 集成。 [S23](<https://wordpress.org/plugins/wp-client-reports/>)

开发者说明，未证实同时对账。

\[E32\] fact / demand / 2020-02-17 — 一位评论者自述通过邮件向客户汇报一个月的维护工作，包括更新和可用率。 [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

一条自选评论，使用情况、付费、节省工时和双来源汇总均无独立核实。

\[E33\] fact / potential / 2026-12-20 — Inspry 的 WordPress 维护服务标价 $199/月，包含更新、安全检查、备份、可用性监控和月度工作报告。 [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

服务包报价，未验证成交、软件预算或工作报告是否包含可用率。

\[E34\] fact / demand / 2026-01 – 2026-11 — 同一份 Oh Dear 样本中，67.3% 的受监测站点至少出现一次故障。厂商报告的站点平均可用率为 98.74%。 [S19](<https://ohdear.app/uptime-statistics>)

发生比例按站点计，可用率按在线时长占观测时长计算。站点总数和平均权重未核实，不能外推所有网站或代理商。

## 来源台账

\[S1\] UptimeRobot pricing · UptimeRobot · official · accessed 2026-12-20 · published unknown [S1](<https://uptimerobot.com/pricing/>)

动态套餐和计费切换可能影响展示。同页部分功能口径存在冲突，未用结账页验证。

\[S2\] Better Stack pricing · Better Stack · official · accessed 2026-12-20 · published unknown [S2](<https://betterstack.com/pricing>)

公开网页正文已读取；产品自述不代表独立体验评测。

\[S3\] OpenStatus pricing · OpenStatus · official · accessed 2026-12-20 · published unknown [S3](<https://www.openstatus.dev/pricing>)

公开网页正文已读取；产品自述不代表独立体验评测。

\[S4\] Uptime Kuma repository · Uptime Kuma project · official · accessed 2026-12-20 · published unknown [S4](<https://github.com/louislam/uptime-kuma>)

读取项目说明及部署方式；没有部署测试，不由 stars 推导客户数。

\[S5\] User-management request \#128 · Uptime Kuma community participants · customer · accessed 2026-12-20 · published 2021-07-30 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

查阅首帖、2026-01-11 依赖记录及 01-13 置顶说明。首帖表态数会变化。

\[S6\] Oh Dear for web agencies · Oh Dear · official · accessed 2026-12-20 · published unknown [S6](<https://ohdear.app/for/web-agencies>)

已读取公开页面；厂商陈述不等于已实现的客户收益。

\[S7\] Oh Dear client reporting · Oh Dear · official · accessed 2026-12-20 · published unknown [S7](<https://ohdear.app/features/client-reporting>)

已读取公开页面；厂商陈述不等于已实现的客户收益。

\[S8\] UptimeRobot agency offering · UptimeRobot · official · accessed 2026-12-20 · published unknown [S8](<https://uptimerobot.com/agency/>)

已读取公开页面；厂商陈述不等于已实现的客户收益。

\[S9\] Instatus pricing · Instatus · official · accessed 2026-12-20 · published unknown [S9](<https://instatus.com/pricing>)

按月标价与年付月均价分列。团队成员与值班人员配额不同。

\[S10\] Atlassian Statuspage pricing · Atlassian · official · accessed 2026-12-20 · published unknown [S10](<https://www.atlassian.com/software/statuspage/pricing>)

已读取公开页面；厂商陈述不等于已实现的客户收益。

\[S11\] Uptime Kuma remote executors \#84 · Uptime Kuma community participants · customer · accessed 2026-12-20 · published 2021-07-19 [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

自选历史诉求，与 S5 属于同一生态；互动数不是客户数。

\[S12\] ClearMyInbox customer case · Better Stack · official · accessed 2026-12-20 · published unknown [S12](<https://betterstack.com/customers/clearmyinbox/>)

正文未核实发布日期。Better Stack 自选案例，未查验付款记录。

\[S13\] Better Stack incident: single-region false notifications · Better Stack · official · accessed 2026-12-20 · published 2026-10-21 [S13](<https://status.betterstack.com/incident/1097882>)

一次厂商公开事故记录；不是产品可靠性排名。

\[S14\] Oh Dear plan structure · Oh Dear · official · accessed 2026-12-20 · published unknown [S14](<https://ohdear.app/pricing>)

已核实按网站数分档；未保留具体配置金额。

\[S15\] Checkly pricing and billing units · Checkly · official · accessed 2026-12-20 · published unknown [S15](<https://www.checklyhq.com/pricing/>)

公开计费单位与用量限制，未核实相同负载下的总价。

\[S16\] TrueLayer external monitoring case · Checkly · official · accessed 2026-12-20 · published unknown [S16](<https://www.checklyhq.com/case-study/truelayer/>)

厂商自选案例，未独立核查账单及因果关系。

\[S17\] Consensys consolidation case · Checkly · official · accessed 2026-12-20 · published unknown [S17](<https://www.checklyhq.com/case-study/consensys/>)

厂商选取的企业案例，不能代表小团队。

\[S18\] Agent-assisted monitoring setup · UptimeRobot · official · accessed 2026-12-20 · published unknown [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

页面更新于 2026-07-29，与 S1、S8 同一厂商。未执行配置。

\[S19\] Oh Dear website uptime statistics (2026 tab) · Oh Dear · official · accessed 2026-12-20 · published unknown [S19](<https://ohdear.app/uptime-statistics>)

同次核对 2026 标签、时长表、站点频次、方法及问答。限厂商监测样本，站点总数和加权方法不详。没有固定版本或原始数据。

\[S20\] There There external outage case · Oh Dear · official · accessed 2026-12-20 · published unknown [S20](<https://ohdear.app/case-studies/there-there>)

文中 Spatie 创始人兼任 Oh Dear 联合创始人，存在关联，不能用于独立购买验证。

\[S21\] MainWP uptime monitoring · MainWP · official · accessed 2026-12-20 · published unknown [S21](<https://mainwp.com/mainwp-uptime-monitoring/>)

对照功能表与客户报告段。兼容清单没有说明如何合并多个来源。

\[S22\] Using multiple uptime monitoring services · MainWP community participants · customer · accessed 2026-12-20 · published 2022-01-29 [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

一个问题和次日回复反映当时配置。合并为一个讨论串。

\[S23\] WP Client Reports plugin listing · WP Client Reports · official · accessed 2026-12-20 · published unknown [S23](<https://wordpress.org/plugins/wp-client-reports/>)

查阅 Pro 功能段。WordPress.org 托管的开发者说明。

\[S24\] Amazing Reports! Lots of Integrations! · WordPress.org reviewer · customer · accessed 2026-12-20 · published 2020-02-17 [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

日期取自 S23 的评论列表，原帖与摘录是同一条评论。作者身份和关联未核实。

\[S25\] WordPress maintenance plans · Inspry · official · accessed 2026-12-20 · published unknown [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

WordPress Maintenance 档。服务商公开报价，未观察到成交。

## 检索记录

| Query | Channel | Outcome | Note |
| --- | --- | --- | --- |
| S1–S20 | direct public page reads | read | 重读原有链接，核对价格、请求、案例和事件期间。 |
| https://ohdear.app/uptime-statistics | direct public page reads | read | S19 对照时长与站点面板，旧总数未能重现。 |
| agency uptime reporting existing UptimeRobot integration client reports monthly MainWP Better Uptime multiple providers | public web search | read | S21–S22 区分当前说明与历史限制。 |
| site:mainwp.com/kb "Advanced Uptime Monitor" "one" API selected providers monitors at a time | public web search | no\_results | 未找到可确定同一客户同时汇总的当前说明。 |
| WP Client Reports / Pro Version Features / Reviews | direct public page reads | read | 查看 S23 功能列表及 S24 评论原文。 |
| web agency wordpress maintenance plans "uptime monitoring" "monthly report" per month agency care price client site services | public web search | read | S25 服务包标价，未见交易。 |
| RFP website maintenance "uptime monitoring" "monthly" reporting maintenance reports website support filetype:pdf uptime monthly reports site:org | public web search | no\_results | 未获得可验证的独立插件采购。搜索范围有限。 |
| site:news.ycombinator.com "UptimeRobot" "pay" uptime paid switched monitoring free "we use" | public web search | no\_results | 未取得双平台汇报支出的可靠证据。 |
| site:uptimerobot.com pricing | public web search + page read | read | 2026-11-29 历史快照 · 打开套餐正文并检查免费和付费条目。 |
| site:betterstack.com uptime pricing | public web search + page read | read | 2026-11-29 历史快照 · 打开定价正文。 |
| site:openstatus.dev pricing | public web search + page read | read | 2026-11-29 历史快照 · 打开定价正文并区分月付与年付。 |
| site:github.com louislam uptime-kuma issues multi user support | public web search + page read | read | 2026-11-29 历史快照 · 打开项目说明与 issue \#128；不由 issue 状态断言当前功能。 |
| site.ohdear.app agencies monitoring client sites reporting | public web search + opened source body | read | 2026-11-29 历史快照 · 发现现有代理商功能，反驳该切口为空白。 |
| site.uptimerobot.com agency client monitoring multi user | public web search + opened source body | read | 2026-11-29 历史快照 · 读取代理商 FAQ；区分品牌页与平台转售。 |
| site.instatus.com pricing status page teammates | public web search + opened source body | read | 2026-11-29 历史快照 · 读取功能配额；动态基础金额仍未知。 |
| Atlassian Statuspage pricing / Uptime Kuma remote executors \#84 | public web search + opened source body | read | 2026-11-29 历史快照 · 读取官方价格和原始社区诉求。 |
| site.betterstack.com customers incident monitoring case study | public web search + opened source body | read | 2026-11-29 历史快照 · 读取厂商选取的客户案例，仅作为采用叙述。 |
| site.github.com uptime monitoring false positives status issue | public web search + opened source body | read | 2026-11-29 历史快照 · 跟进至 Better Stack 官方事故，不推算相对故障率。 |
| Oh Dear marketing retrospective URL | public web search + opened source body | blocked | 2026-11-29 历史快照 · HTTP 410；排除于事实综合。 |
| Oh Dear pricing / OpenStatus pricing / Better Stack pricing / Uptime Kuma repository | public web search + opened source body | read | 2026-11-29 历史快照 · 读取当前定价单位和项目文档。 |
| Checkly pricing, TrueLayer and Consensys cases; UptimeRobot agent setup; Oh Dear uptime cohort and There There case | public web search + opened primary source bodies | read | 2026-11-29 历史快照 · Added buyer mechanisms, adjacent workflow competition, sample limitations and related-party disclosure. No logged-in tests. |

检查仅覆盖结构与算术，不能证明来源真实性或结论正确。
